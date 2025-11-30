import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def load_it():
    base = Path(__file__).resolve().parent.parent
    file = base / "data" / "baltic_it_2024.csv"
    df = pd.read_csv(file)
    return df, base

def summary(df):
    df_p = df.copy()
    df_p.index = df_p.index + 1

    print("Baltijas IT algas 2024")
    print("-----------------------")
    print(df_p)

    hi = df.loc[df["it_wage_eur"].idxmax()]
    lo = df.loc[df["it_wage_eur"].idxmin()]

    print()
    print(f"Augstākā IT alga: {hi['it_wage_eur']} € ({hi['country']})")
    print(f"Zemākā IT alga: {lo['it_wage_eur']} € ({lo['country']})")

def plot_it(df, base):
    out = base / "output"
    out.mkdir(exist_ok=True)

    plt.figure(figsize=(6,4))
    plt.bar(df["country"], df["it_wage_eur"])
    plt.title("IT algas Baltijas valstīs 2024")
    plt.xlabel("Valsts")
    plt.ylabel("IT alga €/mēn.")
    plt.tight_layout()

    f = out / "baltic_it_wages_2024.png"
    plt.savefig(f, dpi=150)
    plt.close()
    print(f"Fails saglabāts: {f}")

def main():
    df, base = load_it()
    summary(df)
    plot_it(df, base)

if __name__ == "__main__":
    main()
