#!/usr/bin/env python3
"""Render publication-ready quantitative audit figures from verified_benchmarks.csv.

Visualizes published meta-analytic point estimates (with source-reported 95% CIs
only where explicitly recorded) without computing a new pooled estimate.
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

EXP_DIR = Path(__file__).resolve().parents[1]
REPO = EXP_DIR.parents[1]
CSV_PATH = EXP_DIR / "data/verified_benchmarks.csv"
EXP_FIG_DIR = EXP_DIR / "figures"
LATEX_FIG_DIR = REPO / "latex/figures"
EXP_FIG_DIR.mkdir(parents=True, exist_ok=True)
LATEX_FIG_DIR.mkdir(parents=True, exist_ok=True)

# Okabe-Ito colorblind-safe palette
CAT_COLORS_A = {
    "Waitlist / inactive": "#D55E00",
    "Placebo / multiverse": "#0072B2",
    "Active / bias-adjusted": "#009E73",
    "Component increment": "#CC79A7",
}

CAT_COLORS_B = {
    "Dropout": "#E69F00",
    "Non-remission / routine": "#D55E00",
    "Relapse": "#CC79A7",
    "Harms & monitoring": "#0072B2",
}


def load_rows(panel: str) -> list[dict]:
    rows = []
    with CSV_PATH.open(newline="") as f:
        for r in csv.DictReader(f):
            if r["panel"] == panel:
                r["value_f"] = float(r["value"])
                r["ci_low_f"] = float(r["ci_low"]) if r["ci_low"] else None
                r["ci_high_f"] = float(r["ci_high"]) if r["ci_high"] else None
                rows.append(r)
    return rows


def setup_style() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 8.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def build_fig1() -> None:
    rows = load_rows("attenuation")
    n = len(rows)
    y = np.arange(n)[::-1]

    fig, ax = plt.subplots(figsize=(8.6, 5.4))
    seen_cats = set()

    for idx, r in enumerate(rows):
        yi = y[idx]
        cat = r["category"]
        col = CAT_COLORS_A[cat]
        lbl = cat if cat not in seen_cats else None
        seen_cats.add(cat)

        val = r["value_f"]
        ax.hlines(yi, 0, val, color=col, alpha=0.35, linewidth=2.2, zorder=2)
        if r["ci_low_f"] is not None and r["ci_high_f"] is not None:
            ax.errorbar(
                val, yi,
                xerr=[[val - r["ci_low_f"]], [r["ci_high_f"] - val]],
                fmt="o", color=col, ecolor=col, elinewidth=1.6, capsize=3.5,
                markersize=6.5, label=lbl, zorder=4,
            )
            txt_x = r["ci_high_f"] + 0.025
        else:
            ax.scatter([val], [yi], color=col, s=46, label=lbl, zorder=4)
            txt_x = val + 0.025

        metric_str = f"{r['metric']}={val:.2f}"
        if r["ci_low_f"] is not None:
            metric_str += f" [{r['ci_low_f']:.2f}, {r['ci_high_f']:.2f}]"
        ax.text(txt_x, yi, f"{metric_str}  ({r['scope_note']})", va="center", fontsize=7.8, color="#222222")

    ax.axvline(0, color="#444444", linewidth=0.9, linestyle="-")
    ax.set_yticks(y)
    ax.set_yticklabels([r["label"] for r in rows])
    ax.set_xlabel("Published standardized effect size (Hedges' g, Cohen's d, or SMD)")
    ax.set_xlim(-0.02, 1.62)
    ax.grid(axis="x", linestyle=":", alpha=0.45, zorder=1)
    ax.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=8.2, title="Benchmark stratum", title_fontsize=8.4)

    fig.suptitle("Published CBT Effect-Size Attenuation Across Comparators, Bias Controls, and Components", x=0.5, y=0.975, fontsize=10.5, fontweight="bold")
    fig.text(
        0.01, 0.01,
        "Note: Published point estimates from distinct, overlapping meta-analyses (not a new pooled estimate). Error bars shown only where source abstracts report 95% CIs.",
        fontsize=7.3, color="#555555",
    )
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])

    for dest in (EXP_FIG_DIR / "fig1_attenuation_and_components.pdf", LATEX_FIG_DIR / "fig1_attenuation_and_components.pdf"):
        fig.savefig(dest, dpi=300)
    fig.savefig(EXP_FIG_DIR / "fig1_attenuation_and_components.png", dpi=220)
    plt.close(fig)


def build_fig2() -> None:
    rows = load_rows("failure")
    n = len(rows)
    y = np.arange(n)[::-1]

    fig, ax = plt.subplots(figsize=(8.6, 4.9))
    seen_cats = set()

    for idx, r in enumerate(rows):
        yi = y[idx]
        cat = r["category"]
        col = CAT_COLORS_B[cat]
        lbl = cat if cat not in seen_cats else None
        seen_cats.add(cat)

        val = r["value_f"]
        ax.barh(yi, val, height=0.62, color=col, alpha=0.85, label=lbl, zorder=3)
        ax.text(val + 1.2, yi, f"{val:.1f}%  ({r['scope_note']})", va="center", fontsize=8.0, color="#222222")

    ax.set_yticks(y)
    ax.set_yticklabels([r["label"] for r in rows])
    ax.set_xlabel("Published percentage (%)")
    ax.set_xlim(0, 128)
    ax.grid(axis="x", linestyle=":", alpha=0.45, zorder=1)
    ax.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=8.2, title="Failure / reporting domain", title_fontsize=8.4)

    fig.suptitle("Published Patient-Level Dropout, Non-Remission, Relapse, and Harm-Monitoring Rates", x=0.5, y=0.975, fontsize=10.5, fontweight="bold")
    fig.text(
        0.01, 0.01,
        "Note: Published rates from cited meta-analyses and routine-care cohorts (not a new pooled estimate). Most failure modes are shared across psychotherapies.",
        fontsize=7.3, color="#555555",
    )
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])

    for dest in (EXP_FIG_DIR / "fig2_failure_cascade.pdf", LATEX_FIG_DIR / "fig2_failure_cascade.pdf"):
        fig.savefig(dest, dpi=300)
    fig.savefig(EXP_FIG_DIR / "fig2_failure_cascade.png", dpi=220)
    plt.close(fig)


def main() -> None:
    setup_style()
    build_fig1()
    build_fig2()
    print("Generated fig1_attenuation_and_components and fig2_failure_cascade.")


if __name__ == "__main__":
    main()
