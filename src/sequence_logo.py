"""Render an information logo from the aligned FASTA."""

from pathlib import Path

import logomaker
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.align_accessible import ALIGNMENT_PATH, read_fasta

LOGO_PATH = ALIGNMENT_PATH.with_name("accessible_sequence_logo.png")


def render_logo(source: Path, destination: Path) -> None:
    """Plot nucleotide information and non-gap coverage by aligned column."""
    records = read_fasta(source.read_text(encoding="ascii"))
    sequences = [sequence for _, sequence in records]
    if (not sequences or not sequences[0] or len({len(seq) for seq in sequences}) != 1
            or any(set(seq) - set("ACGT-") for seq in sequences)):
        raise ValueError("Expected nonempty aligned FASTA with A/C/G/T and gaps")
    counts = logomaker.alignment_to_matrix(sequences, to_type="counts").reindex(
        columns=list("ACGT"), fill_value=0
    )
    coverage = counts.sum(axis=1)
    if (coverage == 0).any():
        raise ValueError("The alignment contains an all-gap column")
    frequencies = counts.div(coverage, axis=0)
    entropy = -(frequencies * np.log2(frequencies.where(frequencies > 0))).sum(axis=1)
    information = frequencies.mul((2 - entropy).clip(lower=0), axis=0)
    columns = range(len(counts))

    fig, (logo_ax, coverage_ax) = plt.subplots(
        2, 1, figsize=(max(8, min(24, len(counts) * 0.37)), 4.5), sharex=True,
        height_ratios=(3, 1), layout="constrained",
    )
    try:
        logomaker.Logo(information, ax=logo_ax, color_scheme="classic")
        logo_ax.set(title=f"Accessible sequence composition (n = {len(sequences):,})",
                    ylabel="Information (bits)", ylim=(0, 2))
        coverage_ax.bar(columns, coverage, color="#526985", width=0.8)
        coverage_ax.set(xlabel="MAFFT alignment column", ylabel="Constructs",
                        xlim=(-0.5, len(counts) - 0.5))
        tick_step = 5 if len(counts) > 50 else 1
        ticks = columns[::tick_step]
        coverage_ax.set_xticks(ticks, [column + 1 for column in ticks])
        fig.savefig(destination, dpi=200)
    finally:
        plt.close(fig)


if __name__ == "__main__":
    render_logo(ALIGNMENT_PATH, LOGO_PATH)
    print(f"wrote {LOGO_PATH}")
