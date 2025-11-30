import pandas as pd

def prepare_latvia():
	df = pd.read_csv("../data/latvia_raw.csv")
	df_prepared = pd.DataFrame({
		"country": "Latvia",
		"year": 2024,
		"sector_name": df["nozare"],
		"wage_eur": df["alga"],
		"region": df["regions"]
	})
	df_prepared.to_csv("../data/latvia_clean.csv", index=False)
	print("Gatavs: latvia_clean.csv")

if __name__ == "__main__":
	prepare_latvia()