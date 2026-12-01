# BMI Calculator — Flask Web App

A minimal Flask application that calculates Body Mass Index from weight in kilograms and height in metres, then displays the result and a conventional adult BMI category.

## Features
- HTML form for weight and height input.
- Server-side numeric, finite-value and range validation.
- BMI calculation using weight ÷ height².
- Result page with rounded BMI and category.
- Separate CSS styling served by Flask.

## Run locally
```bash
git clone https://github.com/sharau09/Flask_BMI_App.git
cd Flask_BMI_App
python -m venv .venv
```
Activate the environment, then:
```bash
pip install flask
python app.py
```
Open http://127.0.0.1:5000.

## Input expectations
- Weight: kilograms, 1–500.
- Height: metres, 0.5–2.7.

## Tech
Python · Flask · HTML · CSS

## Health note
BMI is a rough population-level screening measure, not a diagnosis or complete assessment of health. Standard adult category bands are not appropriate for children and may require different interpretation during pregnancy, for athletes or in individual clinical circumstances. Consult a qualified professional for personal health advice.

## Author
**Sharau Jagtap** · [GitHub](https://github.com/sharau09)
