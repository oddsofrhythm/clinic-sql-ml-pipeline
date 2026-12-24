# Clinic SQL + ML Pipeline

I built this to practise the kind of work healthcare data analysts do with Epic Clarity data: pulling records from separate tables, answering a clinical question, and building a model the front desk could actually use.

*All data is fake, made with `generate_mock_data.py`.*

## Part 1: Do high blood pressure patients wait longer?

I loaded patients, visits and lab results into a SQLite database and joined them into one table using SQL.

| Patients | Average wait |
|---|---|
| Normal BP | 27.5 min |
| High BP (140+) | 41.8 min |

**High-BP patients waited about 14 minutes longer.**

## Part 2: Who is likely to miss their appointment?

I trained a Random Forest to flag likely no-shows, using age, distance from the clinic and wait time.

**What I learned:** my first model scored 70% accuracy but flagged *nobody*. It just guessed "they'll come" every time. A high score meant nothing.

After fixing it (balancing the classes and adding more data), the model:
- caught **72 of 103 no-shows (70%)**
- beat calling patients at random by about **20%**

Its accuracy dropped to 53%, and that's fine: an extra reminder call costs a minute, while a missed no-show costs an empty slot.

## Run it
```bash
pip install pandas scikit-learn joblib
cd files
python load_data.py
python train_model.py
```

**Built with:** Python, SQL (SQLite), pandas, scikit-learn