import math
from pathlib import Path
from flask import Flask, render_template, request, send_from_directory

ROOT = Path(__file__).resolve().parent
app = Flask(__name__, template_folder=str(ROOT), static_folder=None)

@app.get('/static/style.css')
def stylesheet():
    return send_from_directory(ROOT, 'style.css')

@app.get('/')
def home():
    return render_template('index.html')

@app.post('/result')
def result():
    try:
        weight = float(request.form.get('weight', ''))
        height = float(request.form.get('height', ''))
    except (TypeError, ValueError):
        return render_template('index.html', error='Enter valid numeric values.'), 400
    if not math.isfinite(weight) or not math.isfinite(height) or not (1 <= weight <= 500) or not (0.5 <= height <= 2.7):
        return render_template('index.html', error='Use weight 1–500 kg and height 0.5–2.7 m.'), 400
    bmi = weight / (height ** 2)
    category = 'Underweight' if bmi < 18.5 else 'Normal' if bmi < 25 else 'Overweight' if bmi < 30 else 'Obese'
    return render_template('result.html', bmi=round(bmi, 2), category=category)

if __name__ == '__main__':
    app.run(debug=False)
