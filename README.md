# Baltijas algas 2024
## Vizualizācijas

### Vidējās bruto algas Baltijā 2024
![Baltic avg wages](output/baltic_avg_wages_2024.png)

---

### IT algas Baltijas valstīs 2024
![Baltic IT wages](output/baltic_it_wages_2024.png)

---

### IT algas kā % no vidējās algas 2024
![IT premium](output/baltic_it_premium_2024.png)

---


Projekts Python valodā par algu salīdzināšanu starp Baltijas valstīm.

## Ko šeit var izdarīt

1. Salīdzināt vidējās bruto algas Latvijā, Lietuvā un Igaunijā 2024. gadā.
2. Apskatīt IT sektora algas Baltijas valstīs.
3. Paskatīties, cik procentos IT alga pārsniedz vidējo algu katrā valstī.

## Struktūra

- `data/latvia_raw.csv` – Latvija, algas pa nozarēm un reģioniem (manuāli ievadīts, balstīts uz CSP datiem).
- `data/latvia_clean.csv` – Latvija, sakārtots formāts (country, year, sector_name, wage_eur, region).
- `data/baltijas_vid_2024.csv` – vidējās bruto algas LV, LT, EE 2024. gadā (EUR/mēnesī).
- `data/baltic_it_2024.csv` – IT sektora algas LV, LT, EE 2024. gadā.

- `src/prepare_latvia.py` – pārveido `latvia_raw.csv` par `latvia_clean.csv`.
- `src/baltic_compare.py` – salīdzina vidējās algas Baltijā, ģenerē `output/baltic_avg_wages_2024.png`.
- `src/baltic_it_compare.py` – salīdzina IT algas Baltijā.
- `src/baltic_it_premium.py` – aprēķina, cik % IT alga pārsniedz vidējo algu, ģenerē `output/baltic_it_premium_2024.png`.

- `output/` – visi ģenerētie grafiki.

## Tehnoloģijas

- Python 3
- pandas
- matplotlib

## Kā palaist

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python src/baltic_compare.py
python src/baltic_it_compare.py
python src/baltic_it_premium.py
