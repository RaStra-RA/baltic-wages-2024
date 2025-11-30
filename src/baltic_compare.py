import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def load_baltic_avg():
    base_dir = Path(__file__).resolve().parent.parent
    file = base_dir / "data" / "baltijas_vid_2024.csv"
    df = pd.read_csv(file)
    return df, base_dir

def summarize(df):
    print("Baltijas valstu vidējās algas 2024")
    print("--------------------------------")
    df_print = df.copy()
    df_print.index = df_print.index + 1
    print(df_print)

    max_row = df.loc[df["avg_wage_eur"].idxmax()]
    min_row = df.loc[df["avg_wage_eur"].idxmin()]

    print()
    print(f"Augstākā alga: {max_row['avg_wage_eur']} € ({max_row['country']})")
    print(f"Zemākā alga: {min_row['avg_wage_eur']} € ({min_row['country']})")

def plot_baltic(df, base_dir):
    out_dir = base_dir / "output"
    out_dir.mkdir(exist_ok=True)

    plt.figure(figsize=(6, 4))
    plt.bar(df["country"], df["avg_wage_eur"])
    plt.title("Vidējās algas Baltijas valstīs 2024")
    plt.xlabel("Valsts")
    plt.ylabel("Bruto alga €/mēn.")
    plt.tight_layout()

    out_file = out_dir / "baltic_avg_wages_2024.png"
    plt.savefig(out_file, dpi=150)
    plt.close()
    print(f"Fails saglabāts: {out_file}")

def main():
    df, base_dir = load_baltic_avg()
    summarize(df)
    plot_baltic(df, base_dir)

if __name__ == "__main__":
    main()

