"""Compare the published PUM2 energy predictions and STREME motif scores."""

import xml.etree.ElementTree as ET

import matplotlib
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
import pandas as pd

from src.discover_motifs import STREME_OUT
from src.prepare_data import DEFAULT_OUT

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main() -> None:
    report = ET.parse(STREME_OUT / "streme.xml")
    motif = report.find("./motifs/motif")
    if motif is None:
        raise ValueError("STREME reported no motifs")
    alphabet = "ACGU"
    background = {
        value.attrib["letter_id"]: float(value.text)
        for value in report.findall("./model/background_frequencies/alphabet_array/value")
    }
    trim_left = 6
    positions = motif.findall("pos")[trim_left:]
    if not positions:
        raise ValueError("The motif has no positions after trimming")
    frequencies = np.array([[float(pos.attrib[base]) for base in alphabet]
                            for pos in positions])
    frequencies /= frequencies.sum(axis=1, keepdims=True)
    bg = np.array([background[base] for base in alphabet])
    weights = np.log2(frequencies / (bg / bg.sum()))
    width = len(weights)
    base_indices = dict(zip("ACGT", range(len(alphabet))))

    data = pd.read_csv(DEFAULT_OUT / "pum2_binding.csv", usecols=[
        "accessible_sequence", "pum2_dg_25c", "ddg_pred",
    ])
    if not data.accessible_sequence.str.fullmatch(f"[ACGT]{{{width},}}", na=False).all():
        raise ValueError("Every construct must have an A/C/G/T window as wide as the motif")

    scores = []
    for sequence in data.accessible_sequence:
        indices = np.array([base_indices[base] for base in sequence])
        windows = sliding_window_view(indices, width)
        scores.append(weights[np.arange(width), windows].sum(axis=1).max())

    measured = -data.pum2_dg_25c.to_numpy()
    published = 13.45 - data.ddg_pred.to_numpy()
    streme = np.asarray(scores)
    valid = np.isfinite(measured) & np.isfinite(published) & np.isfinite(streme)
    print(f"Common constructs: {valid.sum()} of {len(data)}")

    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(10, 4.5), layout="constrained")
    panels = [
        (published, "A  Jarmoskaite et al. (2019)", "Predicted −ΔG at 25 °C (kcal/mol)", "#245f93"),
        (streme, f"B  {motif.attrib['alt']} (positions {trim_left + 1}–{trim_left + width})", "Best PWM log-odds score (bits)", "#008373"),
    ]
    for ax, (prediction, title, xlabel, color) in zip(axes, panels):
        x, y = prediction[valid], measured[valid]
        ax.scatter(x, y, s=8, alpha=0.25, color=color, linewidths=0)
        pearson = np.corrcoef(x, y)[0, 1]
        spearman = pd.Series(x).rank().corr(pd.Series(y).rank())
        ax.set(title=title, xlabel=xlabel)
        ax.text(0.04, 0.96, f"Pearson r = {pearson:.3f}\nSpearman ρ = {spearman:.3f}",
                transform=ax.transAxes, va="top",
                bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.9})
        ax.grid(alpha=0.2)
        print(f"{title}: Pearson r = {pearson:.3f}, Spearman rho = {spearman:.3f}")
    axes[0].set_ylabel("Measured −ΔG at 25 °C (kcal/mol)")
    bounds = [measured[valid].min(), measured[valid].max()]
    axes[0].plot(bounds, bounds, "--", color="#777777", linewidth=1, zorder=0)
    fig.suptitle(f"PUM2 binding affinity · {valid.sum():,} constructs")
    output = DEFAULT_OUT / "pum2_motif_score_comparison.png"
    fig.savefig(output, dpi=220)
    plt.close(fig)
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
