# Flask BMI Calculator

A small Flask application that calculates Body Mass Index from weight in kilograms and height in metres, then displays the conventional BMI category bands.

## Run locally
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Implementation notes
- The HTML templates (`index.html` and `result.html`) are stored in the repository root and configured as the Flask template directory.
- `style.css` is served through the fixed `/static/style.css` route.
- Server-side validation rejects non-numeric, non-finite and out-of-range inputs.
- The development server runs with debug mode disabled by default.

BMI is a rough population-level screening measure and is not a diagnosis or a complete assessment of health. The categories are not suitable for interpreting children, pregnancy, or individual clinical conditions without professional context.

## Stack
Python · Flask · HTML · CSS

## Author
**Sharau Jagtap** · [GitHub](https://github.com/sharau09)
