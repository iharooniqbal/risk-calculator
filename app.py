import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Portfolio Risk Calculator", page_icon="📈")

st.title("📈 Portfolio Risk Calculator")
st.write("Calculate the return and risk of a portfolio made of two assets.")

# ---------- Inputs ----------
st.subheader("Inputs")
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Asset 1**")
    r1 = st.number_input("Expected return (%)", value=8.0, key="r1")
    s1 = st.number_input("Standard deviation (%)", value=15.0, min_value=0.0, key="s1")

with col2:
    st.markdown("**Asset 2**")
    r2 = st.number_input("Expected return (%)", value=5.0, key="r2")
    s2 = st.number_input("Standard deviation (%)", value=8.0, min_value=0.0, key="s2")

w1 = st.slider("Weight of Asset 1", 0.0, 1.0, 0.5, 0.01)
w2 = 1 - w1
st.caption(f"Weight of Asset 2 = {w2:.2f}")

rho = st.slider("Correlation between the assets", -1.0, 1.0, 0.2, 0.01)


# ---------- Calculations ----------
def portfolio_risk(w, s1, s2, rho):
    variance = (w * s1) ** 2 + ((1 - w) * s2) ** 2 + 2 * w * (1 - w) * rho * s1 * s2
    return np.sqrt(max(variance, 0))


port_return = w1 * r1 + w2 * r2
port_risk = portfolio_risk(w1, s1, s2, rho)

# ---------- Outputs ----------
st.subheader("Results")
m1, m2 = st.columns(2)
m1.metric("Portfolio return", f"{port_return:.2f} %")
m2.metric("Portfolio risk", f"{port_risk:.2f} %")

# ---------- Chart ----------
st.subheader("Risk versus weight of Asset 1")
weights = np.linspace(0, 1, 101)
risks = [portfolio_risk(w, s1, s2, rho) for w in weights]
chart_data = pd.DataFrame({"Portfolio risk (%)": risks}, index=weights)
chart_data.index.name = "Weight of Asset 1"
st.line_chart(chart_data)

st.caption(
    "Formula: risk = sqrt( (w1·s1)² + (w2·s2)² + 2·w1·w2·ρ·s1·s2 )"
)
st.caption("Built by Abdullah")
