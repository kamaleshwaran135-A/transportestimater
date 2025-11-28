import streamlit as st
import pandas as pd

# --------------------------------
# Page Config
# --------------------------------
st.set_page_config(
    page_title="Public Transport Cost Estimator",
    page_icon="🚌",
    layout="wide"
)

# --------------------------------
# Custom CSS
# --------------------------------
st.markdown("""
<style>

body {
    background: linear-gradient(135deg, #FCE4EC, #E3F2FD);
}

.big-title {
    font-size: 46px;
    text-align: center;
    font-weight: 900;
    background: -webkit-linear-gradient(left, #FF5722, #1976D2);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.sub-title {
    font-size: 22px;
    text-align: center;
    font-weight: 500;
    color: #424242;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 5px 18px rgba(0,0,0,0.15);
    margin-bottom: 20px;
}

.result-box {
    background: #FFF8E1;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 6px 20px rgba(0,0,0,0.2);
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Title
# -------------------------
st.markdown("<div class='big-title'>🚌 Public Transport Cost Estimator</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>A modern, beautiful cost calculator built using Streamlit 💛</div>", unsafe_allow_html=True)
st.write("")


# -------------------------
# COST TABLE
# -------------------------
COST_TABLE = {
    "Chennai": {"Bus": 4, "Metro": 6, "Local Train": 5, "Auto": 12},
    "Bangalore": {"Bus": 5, "Metro": 7, "Local Train": 6, "Auto": 13},
    "Mumbai": {"Bus": 3, "Metro": 8, "Local Train": 4, "Auto": 15},
    "Delhi": {"Bus": 3.5, "Metro": 6.5, "Local Train": 5, "Auto": 14},
}


# -------------------------
# INPUTS (Left)
# -------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.header("🔧 Enter Travel Details")

city = st.selectbox("🌍 Select City", list(COST_TABLE.keys()))
mode = st.selectbox("🚆 Mode of Travel", list(COST_TABLE[city].keys()))

distance = st.number_input("📏 One-way Distance (km)", min_value=0.5, step=0.5)

days = st.slider("🗓 Travel Days per Month", 1, 31, 22)

custom_cost = st.checkbox("✏️ Enter custom cost per km?")
if custom_cost:
    cost_per_km = st.number_input("Custom Cost per km (₹)", min_value=1.0)
else:
    cost_per_km = COST_TABLE[city][mode]

multi_trip = st.checkbox("➕ Add second trip (Ex: College → Hostel)?")

if multi_trip:
    distance2 = st.number_input("📏 One-way Distance for Trip 2 (km)", min_value=0.5, step=0.5)
else:
    distance2 = 0

st.markdown("</div>", unsafe_allow_html=True)


# -------------------------
# CALCULATION
# -------------------------
daily_distance = (distance * 2) + (distance2 * 2)
daily_cost = daily_distance * cost_per_km
monthly_cost = daily_cost * days


# -------------------------
# OUTPUT (Right)
# -------------------------
st.markdown("<div class='result-box'>", unsafe_allow_html=True)
st.header("📊 Cost Estimation Summary")

st.write(f"### 🚩 City: **{city}**")
st.write(f"### 🚆 Travel Mode: **{mode}**")
st.write(f"### 💸 Cost per km: **₹{cost_per_km}**")
st.write("---")

st.write(f"### 🔹 Daily Distance: **{daily_distance} km**")
st.write(f"### 🔹 Daily Cost: **₹{daily_cost:.2f}**")
st.write("")

st.write(f"## 💰 Estimated Monthly Cost: **₹{monthly_cost:.2f}**")

st.markdown("</div>", unsafe_allow_html=True)


# -------------------------
# GRAPH (Cost Breakdown)
# -------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.subheader("📈 Cost Breakdown Chart")

data = pd.DataFrame({
    "Category": ["Daily Cost", "Monthly Cost"],
    "Cost": [daily_cost, monthly_cost]
})

st.bar_chart(data, x="Category", y="Cost")

# -------------------------
# Footer
# -------------------------
st.markdown("""
<br><br>
<div style='text-align:center; font-size:16px; color:#444;'>
Made with ❤️ by Streamlit | Customized for your Python Project 🚀  
</div>
""", unsafe_allow_html=True)
