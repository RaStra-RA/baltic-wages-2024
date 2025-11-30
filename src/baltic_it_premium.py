import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def load_data():
    base = Path(__file__).resolve().parent.parent

    avg_file = base / "data" / "baltijas_vid_2024.csv"
    it_file = base / "data" / "baltic_it_2024.csv"

    df_avg = pd.read_csv(avg_file)
    df_it = pd.read_csv(it_file)

    df = pd.merge(df_avg, df_it, on=["country", "year"], how="inner")
    return df, base

def summary(df):
    df = df.copy()
    df["it_premium_pct"] = df["it_wage_eur"] / df["avg_wage_eur"] * 100

    df_print = df[["country", "year", "avg_wage_eur", "it_wage_eur", "it_premium_pct"]].copy()
    df_print.index = df_print.index + 1

    print("IT algas attiecībā pret vidējo algu Baltijā 2024")
    print("----------------------------------------------")
    print(df_print.round({"it_premium_pct": 1}))

    hi = df.loc[df["it_premium_pct"].idxmax()]
    lo = df.loc[df["it_premium_pct"].idxmin()]

    print()
    print(f"Lielākā IT piemaksa: {hi['it_premium_pct']:.1f}% ({hi['country']})")
    print(f"Mazākā IT piemaksa: {lo['it_premium_pct']:.1f}% ({lo['country']})")

def plot_premium(df, base):
    df = df.copy()
    df["it_premium_pct"] = df["it_wage_eur"] / df["avg_wage_eur"] * 100

    out = base / "output"
    out.mkdir(exist_ok=True)

    plt.figure(figsize=(6, 4))
    plt.bar(df["country"], df["it_premium_pct"])
    plt.title("IT algas kā % no vidējās algas, 2024")
    plt.xlabel("Valsts")
    plt.ylabel("IT alga (% no vidējās)")
    plt.tight_layout()

    f = out / "baltic_it_premium_2024.png"
    plt.savefig(f, dpi=150)
    plt.close()
    print(f"Fails saglabāts: {f}")

def main():
    df, base = load_data()
    summary(df)
    plot_premium(df, base)

if __name__ == "__main__":
    main()
