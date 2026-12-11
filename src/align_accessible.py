"""Align accessible sequences by nucleotide similarity with MAFFT."""

import os
from pathlib import Path
from shutil import which
import subprocess
from tempfile import TemporaryDirectory

import pandas as pd

from src.prepare_data import DEFAULT_OUT

ALIGNMENT_PATH = DEFAULT_OUT / "accessible_alignment.fasta"
LOCAL_MAFFT = Path(__file__).resolve().parents[1] / ".venv/mafft/mafft-linux64/mafft.bat"


def read_fasta(content: str) -> list[tuple[str, str]]:
    """Read FASTA records, including wrapped sequence lines."""
    records = []
    for record in content.strip().split(">")[1:]:
        header, *lines = record.splitlines()
        records.append((header.strip(), "".join(lines).upper()))
    return records


def align_accessible(source: Path, destination: Path) -> None:
    """Verify that MAFFT preserves every construct before saving its alignment."""
    data = pd.read_csv(source, usecols=["construct_id", "accessible_sequence"])
    if data.empty or data.isna().any().any() or not data.construct_id.is_unique:
        raise ValueError("Expected complete sequences and unique construct IDs")
    records = list(zip(data.construct_id.astype(str), data.accessible_sequence))
    if any(set(sequence) - set("ACGT") for _, sequence in records):
        raise ValueError("Expected A/C/G/T sequences")
    mafft = os.environ.get("MAFFT") or which("mafft")
    if mafft is None:
        if not LOCAL_MAFFT.is_file():
            raise SystemExit("Install MAFFT or set MAFFT to the executable path.")
        mafft = str(LOCAL_MAFFT)
    with TemporaryDirectory() as directory:
        fasta = Path(directory) / "accessible.fasta"
        fasta.write_text("".join(f">{name}\n{seq}\n" for name, seq in records), encoding="ascii")
        result = subprocess.run(
            [mafft, "--quiet", "--nuc", "--inputorder",
             "--retree", "1", "--maxiterate", "0", str(fasta)],
            stdout=subprocess.PIPE, text=True, check=True,
        )
    aligned = read_fasta(result.stdout)
    if (len({len(seq) for _, seq in aligned}) != 1
            or [(name, seq.replace("-", "")) for name, seq in aligned] != records):
        raise ValueError("MAFFT output does not match the input constructs")
    destination.write_text(
        "".join(f">{name}\n{seq}\n" for name, seq in aligned), encoding="ascii"
    )


if __name__ == "__main__":
    align_accessible(DEFAULT_OUT / "pum2_binding.csv", ALIGNMENT_PATH)
    print(f"wrote {ALIGNMENT_PATH}")
