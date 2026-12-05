# Mean-Variance-Standard-Deviation Calculator

## Files
- `mean_var_std.py`: reusable calculation function required by the project.
- `app.py`: Streamlit user interface.
- `requirements.txt`: Python dependencies.

## Setup
```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Install packages:
```bash
pip install -r requirements.txt
```

Run the UI:
```bash
streamlit run app.py
```

The app accepts nine numbers, displays the 3x3 matrix, calculates statistics
for rows (axis=1), columns (axis=0), and the entire matrix, and allows CSV export.
