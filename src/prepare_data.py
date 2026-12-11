"""Recode the PUM2 RNA-MaP supplementary table into analysis-ready tables.

The source workbook contains three sheets:

* ``Legend``      -- description of sublibraries and RNA sequence modules.
* ``Binding_data`` -- 5,206 RNA constructs with measured binding energies.
* ``Filters``     -- QC summary of variants that passed each criterion.

This module keeps the raw workbook untouched and writes:

* ``pum2_binding.csv``            -- one tidy row per construct.
* ``pum2_p2_model.csv``           -- model-ready matrix for the 8-nt PUM2 register.
* ``library_summary.csv``         -- counts and missingness by design.
* ``column_dictionary.csv``       -- machine-readable column descriptions.
* ``model_metadata.json``         -- conventions for the model-ready matrix.

Run with::

    python -m src.prepare_data
    python -m src.prepare_data --check
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RAW = ROOT / "data" / "1-s2.0-S1097276519302825-mmc4.xlsx"
DEFAULT_OUT = ROOT / "data" / "processed"

ALPHABET = "ACGT"
SOURCE_SHEET = "Binding_data"

# Reference kernels (DNA alphabet) used by the design. Insertions can make the
# actual kernel longer; these are the unperturbed consensus registers.
REFERENCE_KERNELS = {
    "P2": "TGTATATA",
    "P4": "TGTATATTA",
    "P5": "TGTATTATTA",
}

SUBLIBRARY_DESCRIPTIONS = {
    "Ia": "Single mutants of the consensus motifs.",
    "Ib": "Double mutants of the consensus motifs.",
    "Ic": "Randomized residues downstream of the UGUA core (PUM2 positions 5-8).",
    "Id_i": "Variants of upstream positions -3 to -1.",
    "Id_ii": "Variants of flanks -2, -1, +1, +2 around the consensus and UGUA-core variants.",
    "Id_iii": "Variants of flanks -3, -2, -1, +1, +2 around the consensus and UGUA-core variants.",
    "Ie": "Insertions of 1-6 nt into the motif.",
    "If": "Consensus sequences and UGUA-core variants (UAUA, ACAC).",
}

MUTATION_RE = re.compile(r"\[([^\]]+)\]")
SUBSTITUTION_RE = re.compile(r"^([ACGT])([+-]?\d+)([ACGT])$")
INSERTION_RE = re.compile(r"^\+([+-]?\d+)([ACGT]+)$")

# Raw column -> tidy column. Only populated, meaningful columns are kept.
RAW_TO_CLEAN = {
    "Unnamed: 0": "construct_id",
    "Name": "construct_name",
    "Library": "sublibrary",
    "Scaffold": "scaffold",
    "Scaffold_5prime_Sequence": "scaffold_5p",
    "Scaffold_3prime_Sequence": "scaffold_3p",
    "Sequence": "rna_sequence",
    "Accessible_sequence*": "accessible_sequence",
    "PUF_ENTIRE": "puf_entire",
    "PUF_KERNEL": "puf_kernel",
    "PUF_CAP": "puf_cap",
    "PUF_HEAD": "puf_head",
    "PUF_ABDOMEN": "puf_abdomen",
    "PUF_FEET": "puf_feet",
    "PUF_TAIL": "puf_tail",
    "PUF_KERNEL_SEQ": "kernel_seq",
    "PUF_CAP_SEQ": "cap_seq",
    "PUF_HEAD_SEQ": "head_seq",
    "PUF_ABDOMEN_SEQ": "abdomen_seq",
    "PUF_FEET_SEQ": "feet_seq",
    "PUF_TAIL_SEQ": "tail_seq",
    "PUF_MUTATIONS": "n_puf_mutations",
    "PUF_INSERTIONS": "n_puf_insertions",
    "dG_fold_25C [kcal/mol]": "dg_fold_25c",
    "dG_fold_37C [kcal/mol]": "dg_fold_37c",
    "PUM2_dG_25C_mean [kcal/mol]": "pum2_dg_25c",
    "PUM2_dG_25C_error [kcal/mol]": "pum2_dg_25c_err",
    "PUM2_ddG_25C [kcal/mol]": "pum2_ddg_25c",
    "PUM2_number_clusters_25C_replicate1": "pum2_n_clusters_25c_r1",
    "PUM2_number_clusters_25C_replicate2": "pum2_n_clusters_25c_r2",
    "PUM2_dG_37C [kcal/mol]": "pum2_dg_37c",
    "PUM2_dG_37C_error [kcal/mol]": "pum2_dg_37c_err",
    "PUM2_ddG_37C [kcal/mol]": "pum2_ddg_37c",
    "PUM2_number_clusters_37C": "pum2_n_clusters_37c",
    "PUM1_dG [kcal/mol]": "pum1_dg",
    "PUM1_dG_error [kcal/mol]": "pum1_dg_err",
    "PUM1_ddG [kcal/mol]": "pum1_ddg",
    "PUM1_number_clusters": "pum1_n_clusters",
    "mutPUM1_dG [kcal/mol]": "mutpum1_dg",
    "mutPUM1_dG_error [kcal/mol]": "mutpum1_dg_err",
    "mutPUM1_ddG [kcal/mol]": "mutpum1_ddg",
    "mutPUM1_number_clusters": "mutpum1_n_clusters",
    "ddG_pred [kcal/mol]": "ddg_pred",
    "ddG_pred_6U [kcal/mol]": "ddg_pred_6u",
}

COLUMN_DESCRIPTIONS = {
    "construct_id": "Original row number in Binding_data (0..5205); stable identifier.",
    "construct_name": "Full design name (sublibrary_scaffold_modules_[mutations]).",
    "design_detail": "Detailed design group parsed from construct_name (Ia..If, Id_i..Id_iii).",
    "sublibrary": "Source Library column: Ia, Ib, Ic, Id, Ie, If.",
    "scaffold": "RNA scaffold ID: S1a, S1b, S2a, S2b.",
    "scaffold_5p": "Constant 5' scaffold sequence flanking the designed motif.",
    "scaffold_3p": "Constant 3' scaffold sequence flanking the designed motif.",
    "rna_sequence": "Full RNA/DNA construct including scaffold stem.",
    "accessible_sequence": "Sequence used in the global fit; excludes the S2 stem region.",
    "motif_family": "Designed motif family: P2 (PUM2), P4 (Puf4) or P5 (Puf5).",
    "motif_reference_kernel": "Unperturbed consensus kernel for the motif family.",
    "puf_entire": "Module code for the entire designed motif (e.g. P2E.1).",
    "puf_kernel": "Module code for the kernel (head+abdomen+feet) part.",
    "puf_cap": "Module code for the 5' cap.",
    "puf_head": "Module code for the head block of the kernel.",
    "puf_abdomen": "Module code for the abdomen block of the kernel.",
    "puf_feet": "Module code for the feet block of the kernel.",
    "puf_tail": "Module code for the 3' tail.",
    "cap_seq": "Actual 5' cap sequence (empty string if the cap is absent).",
    "kernel_seq": "Actual bound-register sequence (head+abdomen+feet).",
    "head_seq": "Actual head sequence.",
    "abdomen_seq": "Actual abdomen sequence.",
    "feet_seq": "Actual feet sequence.",
    "tail_seq": "Actual 3' tail sequence (empty string if the tail is absent).",
    "motif_seq": "cap_seq + kernel_seq + tail_seq (designed motif without scaffold).",
    "kernel_length": "Length of kernel_seq in nt.",
    "site_start_in_accessible": "0-based start of kernel_seq inside accessible_sequence.",
    "upstream_flank": "Accessible sequence 5' of the kernel.",
    "downstream_flank": "Accessible sequence 3' of the kernel.",
    "flank_up3": "Base at position -3 relative to the kernel (NaN if unavailable).",
    "flank_up2": "Base at position -2 relative to the kernel.",
    "flank_up1": "Base at position -1 relative to the kernel.",
    "flank_down1": "Base at position +1 relative to the kernel.",
    "flank_down2": "Base at position +2 relative to the kernel.",
    "n_puf_mutations": "Source-provided count of designed mutations relative to the module reference.",
    "n_puf_insertions": "Source-provided insertion count (0/1).",
    "mutation_tokens": "Bracketed mutation tokens from construct_name, joined with ';'.",
    "n_substitutions": "Number of substitution tokens decoded from construct_name.",
    "n_insertions_decoded": "Number of insertion tokens decoded from construct_name.",
    "n_unknown_tokens": "Number of mutation tokens that did not match a known pattern.",
    "n_mismatches_vs_reference": "Hamming distance between kernel_seq and motif_reference_kernel (NaN if lengths differ).",
    "dg_fold_25c": "Predicted RNA folding free energy at 25 C, kcal/mol.",
    "dg_fold_37c": "Predicted RNA folding free energy at 37 C, kcal/mol.",
    "pum2_dg_25c": "PUM2 binding free energy at 25 C, kcal/mol.",
    "pum2_dg_25c_err": "Standard error of PUM2 dG at 25 C, kcal/mol.",
    "pum2_ddg_25c": "PUM2 relative binding free energy at 25 C: pum2_dg_25c + 13.45, kcal/mol.",
    "pum2_n_clusters_25c_r1": "Number of clusters in PUM2 25 C replicate 1.",
    "pum2_n_clusters_25c_r2": "Number of clusters in PUM2 25 C replicate 2.",
    "pum2_dg_37c": "PUM2 binding free energy at 37 C, kcal/mol.",
    "pum2_dg_37c_err": "Standard error of PUM2 dG at 37 C, kcal/mol.",
    "pum2_ddg_37c": "PUM2 relative binding free energy at 37 C, kcal/mol.",
    "pum2_n_clusters_37c": "Number of clusters in PUM2 37 C measurement.",
    "pum1_dg": "PUM1 binding free energy, kcal/mol.",
    "pum1_dg_err": "Standard error of PUM1 dG, kcal/mol.",
    "pum1_ddg": "PUM1 relative binding free energy, kcal/mol.",
    "pum1_n_clusters": "Number of clusters in PUM1 measurement.",
    "mutpum1_dg": "mutPUM1 binding free energy, kcal/mol.",
    "mutpum1_dg_err": "Standard error of mutPUM1 dG, kcal/mol.",
    "mutpum1_ddg": "mutPUM1 relative binding free energy, kcal/mol.",
    "mutpum1_n_clusters": "Number of clusters in mutPUM1 measurement.",
    "ddg_pred": "Article thermodynamic model prediction for PUM2 at 25 C, kcal/mol (do not use as a feature).",
    "ddg_pred_6u": "Alternative article model prediction; agrees best with mutPUM1 (do not use as a feature).",
    "has_pum2_25c": "True if PUM2 25 C dG is present.",
    "has_pum2_37c": "True if PUM2 37 C dG is present.",
    "has_pum1": "True if PUM1 dG is present.",
    "has_mutpum1": "True if mutPUM1 dG is present.",
    "is_p2_register": "True for P2-family constructs with an 8-nt kernel (clean PUM2 register).",
}

for _i in range(1, 16):
    COLUMN_DESCRIPTIONS[f"site_p{_i}"] = (
        f"Kernel nucleotide at position {_i} (NaN if kernel is shorter)."
    )


def _design_detail(name: str) -> str:
    """Return the detailed design label, recovering Id_i/Id_ii/Id_iii."""
    parts = name.split("_")
    if parts and parts[0] == "Id" and len(parts) > 1:
        return f"Id_{parts[1]}"
    return parts[0] if parts else ""


def _decode_mutations(name: str) -> dict[str, object]:
    """Decode bracketed tokens such as [T7C], [C-2T], [+4CT], [+-1CCCT]."""
    tokens = MUTATION_RE.findall(name)
    substitutions: list[str] = []
    insertions: list[str] = []
    unknown: list[str] = []
    for token in tokens:
        if INSERTION_RE.match(token):
            insertions.append(token)
        elif SUBSTITUTION_RE.match(token):
            substitutions.append(token)
        else:
            unknown.append(token)
    return {
        "mutation_tokens": ";".join(tokens),
        "n_substitutions": len(substitutions),
        "n_insertions_decoded": len(insertions),
        "n_unknown_tokens": len(unknown),
    }


def _hamming(a: str | float, b: str | float) -> float:
    """Hamming distance for equal-length strings, otherwise NaN."""
    if not isinstance(a, str) or not isinstance(b, str) or len(a) != len(b):
        return np.nan
    return float(sum(x != y for x, y in zip(a, b)))


def _extract_flanks(accessible: str, kernel: str) -> dict[str, object]:
    """Locate the kernel and extract -3..-1 / +1..+2 flanking bases."""
    start = accessible.find(kernel)
    if start < 0:
        return {
            "site_start_in_accessible": np.nan,
            "upstream_flank": np.nan,
            "downstream_flank": np.nan,
            "flank_up3": np.nan,
            "flank_up2": np.nan,
            "flank_up1": np.nan,
            "flank_down1": np.nan,
            "flank_down2": np.nan,
        }
    upstream = accessible[:start]
    downstream = accessible[start + len(kernel):]

    return {
        "site_start_in_accessible": start,
        "upstream_flank": upstream,
        "downstream_flank": downstream,
        "flank_up3": upstream[-3] if len(upstream) >= 3 else np.nan,
        "flank_up2": upstream[-2] if len(upstream) >= 2 else np.nan,
        "flank_up1": upstream[-1] if len(upstream) >= 1 else np.nan,
        "flank_down1": downstream[0] if len(downstream) >= 1 else np.nan,
        "flank_down2": downstream[1] if len(downstream) >= 2 else np.nan,
    }


def load_raw(path: Path) -> pd.DataFrame:
    """Load the Binding_data sheet and keep only meaningful columns."""
    raw = pd.read_excel(path, sheet_name=SOURCE_SHEET)
    missing = sorted(set(RAW_TO_CLEAN) - set(raw.columns))
    if missing:
        raise KeyError(f"Missing expected columns in {path.name}: {missing}")
    return raw[list(RAW_TO_CLEAN)].rename(columns=RAW_TO_CLEAN).copy()


def recode(raw: pd.DataFrame) -> pd.DataFrame:
    """Build the tidy, one-row-per-construct table."""
    df = raw.copy()
    df["construct_id"] = df["construct_id"].astype(int)
    df["design_detail"] = df["construct_name"].map(_design_detail)

    for col in ("cap_seq", "tail_seq"):
        df[col] = df[col].fillna("").astype(str)
    for col in ("kernel_seq", "head_seq", "abdomen_seq", "feet_seq"):
        df[col] = df[col].astype(str)

    df["motif_family"] = df["puf_entire"].str.extract(r"^(P\d)", expand=False)
    df["motif_reference_kernel"] = df["motif_family"].map(REFERENCE_KERNELS)
    df["motif_seq"] = df["cap_seq"] + df["kernel_seq"] + df["tail_seq"]
    df["kernel_length"] = df["kernel_seq"].str.len().astype(int)

    mutation_cols = df["construct_name"].map(_decode_mutations).apply(pd.Series)
    df = pd.concat([df, mutation_cols], axis=1)
    df["n_mismatches_vs_reference"] = [
        _hamming(k, ref)
        for k, ref in zip(df["kernel_seq"], df["motif_reference_kernel"])
    ]

    flank_cols = [
        _extract_flanks(acc, ker)
        for acc, ker in zip(df["accessible_sequence"], df["kernel_seq"])
    ]
    df = pd.concat([df, pd.DataFrame(flank_cols, index=df.index)], axis=1)

    for i in range(1, 16):
        df[f"site_p{i}"] = df["kernel_seq"].str[i - 1]

    for target, flag in [
        ("pum2_dg_25c", "has_pum2_25c"),
        ("pum2_dg_37c", "has_pum2_37c"),
        ("pum1_dg", "has_pum1"),
        ("mutpum1_dg", "has_mutpum1"),
    ]:
        df[flag] = df[target].notna()

    df["is_p2_register"] = (df["motif_family"] == "P2") & (df["kernel_length"] == 8)

    ordered = [c for c in RAW_TO_CLEAN.values() if c in df.columns]
    ordered += [
        "design_detail",
        "motif_family",
        "motif_reference_kernel",
        "motif_seq",
        "kernel_length",
        "site_start_in_accessible",
        "upstream_flank",
        "downstream_flank",
        "flank_up3",
        "flank_up2",
        "flank_up1",
        "flank_down1",
        "flank_down2",
    ]
    ordered += [f"site_p{i}" for i in range(1, 16)]
    ordered += [
        "mutation_tokens",
        "n_substitutions",
        "n_insertions_decoded",
        "n_unknown_tokens",
        "n_mismatches_vs_reference",
        "has_pum2_25c",
        "has_pum2_37c",
        "has_pum1",
        "has_mutpum1",
        "is_p2_register",
    ]
    ordered = list(dict.fromkeys(ordered))
    return df[ordered]


def build_p2_model(tidy: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, object]]:
    """Build an effect-coded design matrix for the 8-nt PUM2 register."""
    p2 = tidy[tidy["is_p2_register"]].copy()
    reference = REFERENCE_KERNELS["P2"]

    core_features: list[str] = []
    for position, ref_base in enumerate(reference, start=1):
        for base in ALPHABET:
            if base == ref_base:
                continue
            column = f"core_p{position}_{base}"
            p2[column] = (p2[f"site_p{position}"] == base).astype("int8")
            core_features.append(column)

    flank_features: list[str] = []
    for flank in ("up3", "up2", "up1", "down1", "down2"):
        for base in ALPHABET:
            column = f"flank_{flank}_{base}"
            p2[column] = (p2[f"flank_{flank}"] == base).astype("int8")
            flank_features.append(column)

    id_columns = [
        "construct_id",
        "construct_name",
        "design_detail",
        "sublibrary",
        "scaffold",
        "kernel_seq",
        "upstream_flank",
        "downstream_flank",
        "flank_up3",
        "flank_up2",
        "flank_up1",
        "flank_down1",
        "flank_down2",
    ]
    target_columns = [
        "pum2_ddg_25c",
        "pum2_ddg_37c",
        "pum2_dg_25c_err",
        "pum2_n_clusters_25c_r1",
        "pum2_n_clusters_25c_r2",
        "ddg_pred",
        "ddg_pred_6u",
    ]
    model = p2[id_columns + core_features + flank_features + target_columns].copy()
    metadata = {
        "subset": "P2 family, 8-nt kernel (is_p2_register == True)",
        "n_rows": int(len(model)),
        "reference_kernel": reference,
        "target": "pum2_ddg_25c",
        "secondary_target": "pum2_ddg_37c",
        "core_features": core_features,
        "flank_features": flank_features,
        "encoding": (
            "Core: effect coding vs the P2 consensus (TGTATATA); one indicator per "
            "non-reference base, reference base gives all zeros. Flanks: full "
            "one-hot for positions -3..-1 and +1..+2."
        ),
        "usage_note": (
            "Fit pum2_ddg_25c ~ intercept + core_features + optional flank features. "
            "Do not use ddg_pred or ddg_pred_6u as features; they are external "
            "predictions from the article."
        ),
    }
    return model, metadata


def build_library_summary(tidy: pd.DataFrame) -> pd.DataFrame:
    """Counts and missingness by detailed design group."""
    summary = (
        tidy.groupby("design_detail", dropna=False)
        .agg(
            n=("construct_id", "size"),
            n_p2_register=("is_p2_register", "sum"),
            frac_pum2_25c=("has_pum2_25c", "mean"),
            frac_pum2_37c=("has_pum2_37c", "mean"),
            frac_pum1=("has_pum1", "mean"),
            frac_mutpum1=("has_mutpum1", "mean"),
        )
        .reset_index()
        .sort_values("design_detail")
    )
    summary["description"] = summary["design_detail"].map(SUBLIBRARY_DESCRIPTIONS)
    return summary


def build_column_dictionary(tidy: pd.DataFrame) -> pd.DataFrame:
    """Machine-readable column descriptions plus dtype and missingness."""
    rows = []
    for column in tidy.columns:
        rows.append(
            {
                "column": column,
                "description": COLUMN_DESCRIPTIONS.get(column, ""),
                "dtype": str(tidy[column].dtype),
                "n_missing": int(tidy[column].isna().sum()),
            }
        )
    return pd.DataFrame(rows)


def validate(tidy: pd.DataFrame) -> dict[str, object]:
    """Check the invariants that the recoding relies on."""
    checks: dict[str, object] = {}
    checks["n_rows"] = int(len(tidy))
    checks["unique_construct_ids"] = bool(tidy["construct_id"].is_unique)
    checks["kernel_in_accessible"] = bool(
        (tidy["kernel_seq"] == "").sum() == 0
        and tidy.apply(
            lambda r: r["kernel_seq"] in r["accessible_sequence"], axis=1
        ).all()
    )
    checks["motif_in_accessible"] = bool(
        tidy.apply(lambda r: r["motif_seq"] in r["accessible_sequence"], axis=1).all()
    )
    checks["kernel_equals_head_abdomen_feet"] = bool(
        (tidy["kernel_seq"] == tidy["head_seq"] + tidy["abdomen_seq"] + tidy["feet_seq"]).all()
    )
    offset = tidy["pum2_dg_25c"] - tidy["pum2_ddg_25c"]
    checks["ddg_offset_25c"] = {
        "min": float(offset.min()),
        "max": float(offset.max()),
    }
    checks["ddg_offset_constant"] = bool(np.isclose(offset, -13.45).all())
    checks["unknown_mutation_tokens"] = int(tidy["n_unknown_tokens"].sum())
    checks["n_p2_register"] = int(tidy["is_p2_register"].sum())
    return checks


def write_outputs(tidy: pd.DataFrame, out_dir: Path) -> None:
    """Write all derived tables and metadata."""
    out_dir.mkdir(parents=True, exist_ok=True)
    model, metadata = build_p2_model(tidy)

    tidy.to_csv(out_dir / "pum2_binding.csv", index=False)
    model.to_csv(out_dir / "pum2_p2_model.csv", index=False)
    build_library_summary(tidy).to_csv(out_dir / "library_summary.csv", index=False)
    build_column_dictionary(tidy).to_csv(out_dir / "column_dictionary.csv", index=False)
    (out_dir / "model_metadata.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print(f"wrote {out_dir / 'pum2_binding.csv'} ({tidy.shape[0]} x {tidy.shape[1]})")
    print(f"wrote {out_dir / 'pum2_p2_model.csv'} ({model.shape[0]} x {model.shape[1]})")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=DEFAULT_RAW, help="Source .xlsx file")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output directory")
    parser.add_argument(
        "--check", action="store_true", help="Only load and validate; do not write outputs"
    )
    args = parser.parse_args()

    raw = load_raw(args.raw)
    tidy = recode(raw)
    checks = validate(tidy)
    print(json.dumps(checks, indent=2, ensure_ascii=False))

    if not args.check:
        write_outputs(tidy, args.out)


if __name__ == "__main__":
    main()
