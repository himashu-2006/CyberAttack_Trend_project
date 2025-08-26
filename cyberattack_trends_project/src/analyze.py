import argparse, os
import pandas as pd
import matplotlib.pyplot as plt
from utils import load_data, summarize_by_sector, summarize_by_vector, summarize_by_year

def plot_sector_bar(df_sector, outdir):
    plt.figure(figsize=(8,5))
    plt.bar(df_sector["sector"], df_sector["incidents"])
    plt.title("Sector-wise Cyberattack Frequency")
    plt.xlabel("Sectors")
    plt.ylabel("Total Incidents")
    plt.xticks(rotation=30, ha="right")
    path = os.path.join(outdir, "sector_bar.png")
    plt.tight_layout(); plt.savefig(path); plt.close(); return path

def plot_vector_pie(df_vector, outdir):
    plt.figure(figsize=(6,6))
    plt.pie(df_vector["incidents"], labels=df_vector["vector"], autopct="%1.0f%%", startangle=140)
    plt.title("Attack Vector Distribution")
    path = os.path.join(outdir, "vector_pie.png")
    plt.tight_layout(); plt.savefig(path); plt.close(); return path

def plot_yearly_trend(df_year, outdir):
    plt.figure(figsize=(8,5))
    plt.plot(df_year["year"], df_year["incidents"], marker="o")
    plt.title("Yearly Reported Cyberattacks Trend")
    plt.xlabel("Year"); plt.ylabel("Total Incidents")
    path = os.path.join(outdir, "yearly_trend.png")
    plt.tight_layout(); plt.savefig(path); plt.close(); return path

def plot_sector_vector_heatmap(df, outdir):
    piv = df.pivot_table(index="sector", columns="vector", values="incidents", aggfunc="sum", fill_value=0)
    plt.figure(figsize=(8,5))
    plt.imshow(piv.values, aspect="auto")
    plt.title("Heatmap: Sector × Attack Vector (incidents)")
    plt.xlabel("Attack Vectors"); plt.ylabel("Sectors")
    plt.xticks(ticks=range(piv.shape[1]), labels=list(piv.columns), rotation=30, ha="right")
    plt.yticks(ticks=range(piv.shape[0]), labels=list(piv.index))
    plt.colorbar()
    path = os.path.join(outdir, "heatmap_sector_vector.png")
    plt.tight_layout(); plt.savefig(path); plt.close(); return path

def main():
    ap = argparse.ArgumentParser(description="Analyze sector-wise cyberattacks and generate charts.")
    ap.add_argument("--input", required=True)
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    df = load_data(args.input)
    s = summarize_by_sector(df); v = summarize_by_vector(df); y = summarize_by_year(df)
    files = [
        plot_sector_bar(s, args.outdir),
        plot_vector_pie(v, args.outdir),
        plot_yearly_trend(y, args.outdir),
        plot_sector_vector_heatmap(df, args.outdir)
    ]
    print("\n".join(files))

if __name__ == "__main__":
    main()
