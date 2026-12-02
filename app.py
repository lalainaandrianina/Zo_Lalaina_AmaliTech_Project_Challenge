import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="The Last Mile Logistics Auditor",
    page_icon="📦",
    layout="wide"
)

# Simple green colour palette
GREEN = "#368460"
DARK_GREEN = "#1C5642"
PALE_GREEN = "#E0F1E8"
GREY = "#5B6B62"

st.markdown(
    """
    <style>
    .stApp { background-color: #F7FAF8; }
    h1, h2, h3 { color: #1C5642; }
    div[data-testid="stMetric"] {
        background: #E0F1E8;
        border: 1px solid #C8E3D4;
        padding: 14px;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("The last mile logistics auditor")
st.caption("Delivery performance in Brazilian e-commerce | AmaliTech Data Engineering Project Challenge")

DATA_DIR = Path(__file__).parent / "outputs"

@st.cache_data
def load_data():
    monthly = pd.read_csv(DATA_DIR / "monthly_delivery_performance.csv")
    states = pd.read_csv(DATA_DIR / "state_delivery_performance.csv")
    reviews = pd.read_csv(DATA_DIR / "customer_satisfaction_by_delivery.csv")
    categories = pd.read_csv(DATA_DIR / "category_delivery_performance.csv")
    return monthly, states, reviews, categories

try:
    monthly, states, reviews, categories = load_data()
except Exception as exc:
    st.error(
        "The result files could not be loaded. Please check that the four CSV files "
        "are inside the outputs folder in the GitHub repository."
    )
    st.exception(exc)
    st.stop()

# The notebook exports grouped tables with their index included.
def find_column(frame, candidates):
    for candidate in candidates:
        if candidate in frame.columns:
            return candidate
    return frame.columns[0]

state_col = find_column(states, ["customer_state", "Unnamed: 0"])
month_col = find_column(monthly, ["purchase_month", "Unnamed: 0"])
review_col = find_column(reviews, ["delivery_status", "Unnamed: 0"])
category_col = find_column(categories, ["product_category_english", "Unnamed: 0"])

for frame, col in [(states, state_col), (monthly, month_col), (reviews, review_col), (categories, category_col)]:
    if col == "Unnamed: 0":
        frame.rename(columns={col: "group"}, inplace=True)

state_col = "group" if state_col == "Unnamed: 0" else state_col
month_col = "group" if month_col == "Unnamed: 0" else month_col
review_col = "group" if review_col == "Unnamed: 0" else review_col
category_col = "group" if category_col == "Unnamed: 0" else category_col

# Overall indicators from state totals.
total_orders = int(states["total_orders"].sum())
late_orders = int(states["late_orders"].sum())
late_rate = (late_orders / total_orders * 100) if total_orders else 0
on_time_orders = total_orders - late_orders

c1, c2, c3 = st.columns(3)
c1.metric("Delivered orders analysed", f"{total_orders:,}")
c2.metric("Late delivery rate", f"{late_rate:.2f}%")
c3.metric("Orders delivered on time", f"{on_time_orders:,}")

st.markdown("---")

left, right = st.columns(2)

with left:
    st.subheader("Late delivery rate by state")
    state_plot = states.sort_values("late_percentage", ascending=True)
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.barh(state_plot[state_col], state_plot["late_percentage"], color=GREEN)
    ax.set_xlabel("Late deliveries (%)")
    ax.set_ylabel("Customer state")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", alpha=0.2)
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with right:
    st.subheader("Average review score by delivery status")
    review_plot = reviews.copy()
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.bar(
        review_plot[review_col].astype(str),
        review_plot["average_review_score"],
        color=[GREEN, "#D6A64B", "#C96B4B"][:len(review_plot)]
    )
    ax.set_ylabel("Average review score")
    ax.set_ylim(0, 5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.2)
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

st.markdown("---")
st.subheader("Monthly delivery performance")

monthly_plot = monthly.copy()
monthly_plot[month_col] = monthly_plot[month_col].astype(str)
monthly_plot = monthly_plot.sort_values(month_col)

fig, ax1 = plt.subplots(figsize=(11, 4.5))
ax1.bar(monthly_plot[month_col], monthly_plot["total_orders"], color=PALE_GREEN, label="Orders")
ax1.set_ylabel("Number of orders", color=DARK_GREEN)
ax1.tick_params(axis="x", rotation=55)
ax2 = ax1.twinx()
ax2.plot(monthly_plot[month_col], monthly_plot["late_percentage"], color=GREEN, marker="o", linewidth=2, label="Late rate")
ax2.set_ylabel("Late delivery rate (%)", color=GREEN)
ax1.spines[["top"]].set_visible(False)
ax2.spines[["top"]].set_visible(False)
fig.tight_layout()
st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.markdown("---")
st.subheader("Product categories with higher late delivery rates")
category_plot = categories.sort_values("late_percentage", ascending=False).head(10).sort_values("late_percentage")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(category_plot[category_col].astype(str), category_plot["late_percentage"], color=GREEN)
ax.set_xlabel("Late items (%)")
ax.set_ylabel("Product category")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="x", alpha=0.2)
st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.caption(
    "Source: Olist Brazilian E-Commerce Public Dataset. "
    "Late includes both Late and Super Late deliveries. "
    "The analysis describes associations and does not establish causes."
)
