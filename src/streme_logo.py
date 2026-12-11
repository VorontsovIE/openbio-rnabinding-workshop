"""Render the top STREME motif as an information logo."""

import xml.etree.ElementTree as ET

import logomaker
import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.discover_motifs import STREME_OUT


def main() -> None:
    report = ET.parse(STREME_OUT / "streme.xml")
    motif = report.find("./motifs/motif")
    if motif is None:
        raise SystemExit("STREME reported no enriched motifs.")
    bases = list("ACGU")
    probabilities = pd.DataFrame(
        [[float(pos.attrib[base]) for base in bases] for pos in motif.findall("pos")],
        columns=bases,
    )
    probabilities = probabilities.div(probabilities.sum(axis=1), axis=0)
    entropy = -(probabilities * np.log2(probabilities.where(probabilities > 0))).sum(axis=1)
    heights = probabilities.mul((2 - entropy).clip(lower=0), axis=0)
    fig, ax = plt.subplots(figsize=(8, 3), layout="constrained")
    logomaker.Logo(heights, ax=ax, color_scheme="classic")
    ax.set(title=f"{motif.attrib['alt']} · {motif.attrib['id'].split('-', 1)[1]}",
           xlabel="Motif position", ylabel="Information (bits)", ylim=(0, 2))
    ax.set_xticks(range(len(heights)), range(1, len(heights) + 1))
    output = STREME_OUT / "top_motif_logo.png"
    fig.savefig(output, dpi=200)
    plt.close(fig)
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
