"""Regenerate the two review figures with matplotlib (optional)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from collections import Counter
from review import ROOT, read_table


def main():
    out = ROOT / "figures"
    out.mkdir(exist_ok=True)
    rows = read_table("operations.csv")
    tiers = ["2+", "1", "0"]
    counts = Counter((r["original_58_whole_use_bin"], r["reconstruction_status"]) for r in rows)
    fig, ax = plt.subplots(figsize=(7.6, 3.4), layout="constrained")
    left = [0] * 3
    for status, label, color in [("derived", "Locally derived", "#00736b"), ("open", "Open", "#b74f16"), ("scope", "Scope corrected", "#61718e")]:
        values = [counts[t,status] for t in tiers]
        ax.barh(tiers, values, left=left, color=color, label=label)
        for y, v in enumerate(values):
            if v:
                ax.text(left[y] + v/2, y, str(v), ha="center", va="center", color="white", fontsize=10)
        left = [l+v for l,v in zip(left, values)]
    ax.invert_yaxis()
    ax.set(ylabel="Earlier whole-operation uses", xlabel="Operations in the frozen atlas", title="Historical precedent and local reconstruction (58 operations)")
    ax.legend(loc="lower right", fontsize=8)
    fig.savefig(out/"historical-reconstruction.png", dpi=180)
    plt.close(fig)
    comparisons = read_table("cluster-agreement.csv")
    fig, ax = plt.subplots(figsize=(8.0, 3.6), layout="constrained")
    for i, r in enumerate(comparisons):
        val = float(r["ari"])
        ax.barh(i, val, color="#355e83")
        ax.text(val+.012, i, f"{val:.3f}   n={int(r['shared']):,}", va="center", fontsize=9)
    ax.set_yticks(range(len(comparisons)), [r["left"]+" / "+r["right"] for r in comparisons])
    ax.invert_yaxis()
    ax.set(xlim=(0,1.15), xticks=[0,.25,.5,.75,1], xlabel="Adjusted Rand index", title="Partition agreement depends on the features and comparison population")
    fig.savefig(out/"cluster-agreement.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
