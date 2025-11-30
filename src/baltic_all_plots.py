import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def load_data():
    base = Path(__file__).resolve().parent.parent

    avg_file = base / "data" / "baltijas_vid_2024.csv"
    it_file = base / "data" / "baltic_it_2024.csv"

    df_avg = pd.read_csv(avg_file)
    df_it = pd.read_csv(it_file)

    df_all = pd.merge(df_avg, df_it, on=["country", "year"], how="inner")
    df_all["it_premium_pct"] = df_all["it_wage_eur"] / df_all["avg_wage_eur"] * 100

    return df_avg, df_it, df_all, base

def add_value_labels(ax, values, is_percent=False):
    for i, v in enumerate(values):
        if is_percent:
            label = f"{v:.1f}%"
        else:
            label = f"{v:.0f}"
        ax.text(i, v, label, ha="center", va="bottom", fontsize=9)

def plot_avg(df_avg, base):
    out = base / "output"
    out.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(df_avg["country"], df_avg["avg_wage_eur"])
    ax.set_title("Vidējās algas Baltijas valstīs 2024")
    ax.set_xlabel("Valsts")
    ax.set_ylabel("Bruto alga €/mēn.")
    add_value_labels(ax, df_avg["avg_wage_eur"].values)
    fig.tight_layout()

    f = out / "baltic_avg_wages_2024_nice.png"
    fig.savefig(f, dpi=150)
    plt.close(fig)
    print(f"Fails saglabāts: {f}")

def plot_it(df_it, base):
    out = base / "output"
    out.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(df_it["country"], df_it["it_wage_eur"])
    ax.set_title("IT algas Baltijas valstīs 2024")
    ax.set_xlabel("Valsts")
    ax.set_ylabel("IT alga €/mēn.")
    add_value_labels(ax, df_it["it_wage_eur"].values)
    fig.tight_layout()

    f = out / "baltic_it_wages_2024_nice.png"
    fig.savefig(f, dpi=150)
    plt.close(fig)
    print(f"Fails saglabāts: {f}")

def plot_premium(df_all, base):
    out = base / "output"
    out.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(df_all["country"], df_all["it_premium_pct"])
    ax.set_title("IT algas kā % no vidējās algas, 2024")
    ax.set_xlabel("Valsts")
    ax.set_ylabel("IT alga (% no vidējās)")
    add_value_labels(ax, df_all["it_premium_pct"].values, is_percent=True)
    fig.tight_layout()

    f = out / "baltic_it_premium_2024_nice.png"
    fig.savefig(f, dpi=150)
    plt.close(fig)
    print(f"Fails saglabāts: {f}")

def main():
    df_avg, df_it, df_all, base = load_data()
    plot_avg(df_avg, base)
    plot_it(df_it, base)
    plot_premium(df_all, base)

if __name__ == "__main__":
    main()
