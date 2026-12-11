"""Discover enriched motifs in the accessible sequences with STREME."""

import os
from pathlib import Path
from shutil import which
import subprocess

import pandas as pd

from src.prepare_data import DEFAULT_OUT

STREME_OUT = DEFAULT_OUT / "streme"
LOCAL_STREME = Path(__file__).resolve().parents[1] / ".venv/meme/bin/streme"


def main() -> None:
    streme = os.environ.get("STREME") or which("streme")
    if streme is None:
        if not LOCAL_STREME.is_file():
            raise SystemExit("Install STREME or set STREME to the executable path.")
        streme = str(LOCAL_STREME)
    data = pd.read_csv(DEFAULT_OUT / "pum2_binding.csv",
                       usecols=["construct_id", "accessible_sequence"])
    if (data.empty or data.isna().any().any() or not data.construct_id.is_unique
            or not data.accessible_sequence.str.fullmatch("[ACGT]+").all()):
        raise ValueError("Expected complete A/C/G/T sequences and unique construct IDs")
    fasta = DEFAULT_OUT / "accessible_sequences.fasta"
    fasta.write_text("".join(
        f">{row.construct_id}\n{row.accessible_sequence}\n"
        for row in data.itertuples(index=False)
    ), encoding="ascii")
    subprocess.run(
        [streme, "--rna", "--seed", "0",
         "--minw", "6", "--maxw", "15", "--p", str(fasta), "--oc", str(STREME_OUT)],
        check=True,
    )


if __name__ == "__main__":
    main()
