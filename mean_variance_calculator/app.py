import streamlit as st
import pandas as pd
import numpy as np
from mean_var_std import calculate

st.set_page_config(
    page_title="Mean • Variance • Standard Deviation",
    page_icon="📊",
    layout="wide",
)

# ---------- Styling ----------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f5f7ff 0%, #eef3fb 100%);
    }
    .main .block-container {
        max-width: 1150px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }
    .hero {
        padding: 1.6rem 1.8rem;
        border-radius: 22px;
        color: white;
        background: linear-gradient(110deg, #172554, #3156a6);
        margin-bottom: 1.3rem;
        box-shadow: 0 12px 30px rgba(23, 37, 84, .15);
    }
    .hero h1 { margin: 0; font-size: 2.15rem; }
    .hero p { margin: .55rem 0 0; color: #dbeafe; }
    .section-card {
        background: white;
        border: 1px solid #e4eaf4;
        border-radius: 18px;
        padding: 1.15rem 1.25rem;
        box-shadow: 0 5px 18px rgba(35, 55, 90, .05);
    }
    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #e4eaf4;
        padding: 14px 16px;
        border-radius: 15px;
    }
    .small-note { color: #64748b; font-size: .9rem; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>📊 Statistics Matrix Calculator</h1>
    <p>Explore mean, variance, standard deviation, minimum, maximum and sum
    across a 3 × 3 matrix.</p>
</div>
""", unsafe_allow_html=True)

# ---------- Input ----------
st.subheader("1. Enter your numbers")
st.write("Enter exactly nine numbers. They will be arranged into a 3 × 3 matrix.")

if "matrix_values" not in st.session_state:
    st.session_state.matrix_values = [0, 1, 2, 3, 4, 5, 6, 7, 8]

def load_example():
    st.session_state.matrix_values = [0, 1, 2, 3, 4, 5, 6, 7, 8]

top_left, top_right = st.columns([4, 1])
with top_left:
    st.caption("Tip: use the example button to restore the sample numbers.")
with top_right:
    st.button("↺ Load example", use_container_width=True, on_click=load_example)

with st.form("matrix_form"):
    entered = []
    for row in range(3):
        cols = st.columns(3)
        for col in range(3):
            index = row * 3 + col
            with cols[col]:
                value = st.number_input(
                    f"Row {row + 1}, Column {col + 1}",
                    value=float(st.session_state.matrix_values[index]),
                    step=1.0,
                    key=f"cell_{index}",
                )
                entered.append(value)

    submitted = st.form_submit_button(
        "Calculate statistics",
        type="primary",
        use_container_width=True,
    )

# Keep initial display useful, even before pressing calculate.
if submitted:
    st.session_state.matrix_values = entered
    try:
        st.session_state.calculation_result = calculate(entered)
        st.session_state.calculation_matrix = np.array(entered).reshape(3, 3)
    except ValueError as error:
        st.error(str(error))

if "calculation_result" not in st.session_state:
    initial_values = st.session_state.matrix_values
    st.session_state.calculation_result = calculate(initial_values)
    st.session_state.calculation_matrix = np.array(initial_values).reshape(3, 3)

result = st.session_state.calculation_result
matrix = st.session_state.calculation_matrix

# ---------- Matrix preview ----------
st.divider()
st.subheader("2. Matrix preview")
matrix_col, explanation_col = st.columns([1.1, 1.9])

with matrix_col:
    matrix_df = pd.DataFrame(
        matrix,
        index=["Row 1", "Row 2", "Row 3"],
        columns=["Column 1", "Column 2", "Column 3"],
    )
    st.dataframe(matrix_df, use_container_width=True)

with explanation_col:
    st.markdown("""
    <div class="section-card">
        <h4>How the axes work</h4>
        <p><b>Rows (axis=1):</b> calculates across each horizontal row.</p>
        <p><b>Columns (axis=0):</b> calculates down each vertical column.</p>
        <p><b>Flattened:</b> calculates one result using all nine values.</p>
        <p class="small-note">The result order below is Rows → Columns → Entire matrix.</p>
    </div>
    """, unsafe_allow_html=True)

# ---------- Summary metrics ----------
st.divider()
st.subheader("3. Overall statistics")
summary_cols = st.columns(4)
summary_items = [
    ("Mean", result["mean"][2]),
    ("Variance", result["variance"][2]),
    ("Std. deviation", result["standard deviation"][2]),
    ("Total sum", result["sum"][2]),
]
for col, (label, value) in zip(summary_cols, summary_items):
    col.metric(label, f"{value:.4f}" if isinstance(value, float) else value)

# ---------- Detailed results ----------
st.divider()
st.subheader("4. Detailed results")

metric_names = [
    ("Mean", "mean"),
    ("Variance", "variance"),
    ("Standard deviation", "standard deviation"),
    ("Maximum", "max"),
    ("Minimum", "min"),
    ("Sum", "sum"),
]

tabs = st.tabs([name for name, _ in metric_names])
for tab, (display_name, key) in zip(tabs, metric_names):
    with tab:
        values = result[key]
        result_table = pd.DataFrame(
            {
                "Rows (axis=1)": values[0],
                "Columns (axis=0)": values[1],
            },
            index=["Position 1", "Position 2", "Position 3"],
        )
        st.dataframe(result_table, use_container_width=True)
        st.metric(f"Entire matrix — {display_name}", values[2])

# ---------- Download ----------
st.divider()
st.subheader("5. Export results")
export_data = {
    "Statistic": [name for name, _ in metric_names],
    "Rows (axis=1)": [result[key][0] for _, key in metric_names],
    "Columns (axis=0)": [result[key][1] for _, key in metric_names],
    "Entire matrix": [result[key][2] for _, key in metric_names],
}
csv_df = pd.DataFrame(export_data)
st.download_button(
    "⬇ Download results as CSV",
    data=csv_df.to_csv(index=False).encode("utf-8"),
    file_name="mean_variance_standard_deviation_results.csv",
    mime="text/csv",
    use_container_width=True,
)

st.caption("Built with Python, NumPy, Pandas and Streamlit.")
