from pathlib import Path
import io
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Inventory Analytics Dashboard",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).parent
DEFAULT_DATA = ROOT / "data" / "inventory.csv"

REQUIRED_COLUMNS = [
    "product_id", "product_name", "category", "supplier", "stock",
    "reorder_point", "unit_cost", "units_sold", "sales_revenue",
    "last_restocked", "lead_time_days"
]

st.markdown("""
<style>
    .block-container {padding-top: 1.6rem; padding-bottom: 2rem;}
    div[data-testid="stMetric"] {
        background: rgba(128,128,128,0.08);
        border: 1px solid rgba(128,128,128,0.18);
        padding: 14px 16px;
        border-radius: 12px;
    }
    .small-note {color: #777; font-size: 0.88rem;}
</style>
""", unsafe_allow_html=True)


def load_inventory(uploaded_file=None):
    """Load uploaded CSV or the bundled sample dataset and validate its schema."""
    if uploaded_file is not None:
        raw = pd.read_csv(uploaded_file)
        source = uploaded_file.name
    else:
        raw = pd.read_csv(DEFAULT_DATA)
        source = "Built-in sample dataset"

    missing = [col for col in REQUIRED_COLUMNS if col not in raw.columns]
    if missing:
        raise ValueError("Missing required column(s): " + ", ".join(missing))

    data = raw[REQUIRED_COLUMNS].copy()
    numeric_cols = ["stock", "reorder_point", "unit_cost", "units_sold", "sales_revenue", "lead_time_days"]
    for col in numeric_cols:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data["last_restocked"] = pd.to_datetime(data["last_restocked"], errors="coerce")

    data = data.dropna(subset=["product_id", "product_name", "category", "stock",
                               "reorder_point", "unit_cost", "units_sold", "sales_revenue"])
    data = data[(data["stock"] >= 0) & (data["reorder_point"] >= 0) &
                (data["unit_cost"] >= 0) & (data["units_sold"] >= 0) &
                (data["sales_revenue"] >= 0)]
    data["stock"] = data["stock"].astype(int)
    data["reorder_point"] = data["reorder_point"].astype(int)
    data["units_sold"] = data["units_sold"].astype(int)
    data["lead_time_days"] = data["lead_time_days"].fillna(0).astype(int)
    data["inventory_value"] = data["stock"] * data["unit_cost"]
    data["stock_status"] = np.select(
        [data["stock"].eq(0), data["stock"].le(data["reorder_point"])],
        ["Out of Stock", "Low Stock"],
        default="Healthy"
    )
    data["reorder_quantity"] = np.maximum(
        data["reorder_point"] * 2 - data["stock"], 0
    ).astype(int)
    data["sales_velocity"] = data["units_sold"] / 30.0
    return data, source


def money(value):
    return f"₹{value:,.0f}"


st.title("📦 Inventory Analytics Dashboard")
st.caption("Monitor stock health, identify replenishment needs and explore product performance.")

with st.sidebar:
    st.header("Data & filters")
    uploaded = st.file_uploader("Upload inventory CSV", type=["csv"])
    st.caption("No file? The dashboard opens with the included sample dataset.")
    st.divider()

try:
    inventory, source_name = load_inventory(uploaded)
except Exception as exc:
    st.error(f"Could not load the inventory file: {exc}")
    st.info("Use the sample CSV in the project's data folder as a template.")
    st.stop()

with st.sidebar:
    st.caption(f"Data source: **{source_name}**")
    categories = sorted(inventory["category"].dropna().unique().tolist())
    selected_categories = st.multiselect("Category", categories, default=categories)
    status_options = ["Healthy", "Low Stock", "Out of Stock"]
    selected_status = st.multiselect("Stock status", status_options, default=status_options)
    search_text = st.text_input("Search product or SKU", placeholder="e.g. mouse or SKU-0001")

filtered = inventory[
    inventory["category"].isin(selected_categories) &
    inventory["stock_status"].isin(selected_status)
].copy()
if search_text.strip():
    mask = (
        filtered["product_name"].str.contains(search_text, case=False, na=False) |
        filtered["product_id"].str.contains(search_text, case=False, na=False)
    )
    filtered = filtered[mask]

if filtered.empty:
    st.warning("No products match the selected filters. Adjust the filters in the sidebar.")
    st.stop()

total_products = len(filtered)
total_units = int(filtered["stock"].sum())
inventory_value = float(filtered["inventory_value"].sum())
low_count = int(filtered["stock_status"].isin(["Low Stock", "Out of Stock"]).sum())
total_sold = int(filtered["units_sold"].sum())

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Products", f"{total_products:,}")
k2.metric("Units in stock", f"{total_units:,}")
k3.metric("Inventory value", money(inventory_value))
k4.metric("Needs attention", f"{low_count:,}")
k5.metric("Units sold", f"{total_sold:,}")

st.divider()
left, right = st.columns(2)
with left:
    st.subheader("Stock level by category")
    category_stock = filtered.groupby("category", as_index=False)["stock"].sum().sort_values("stock", ascending=False)
    fig = px.bar(category_stock, x="category", y="stock", color="category",
                 labels={"category": "Category", "stock": "Units in stock"},
                 title=None)
    fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Units", margin=dict(t=15, b=10))
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Inventory health")
    health = filtered["stock_status"].value_counts().reindex(status_options, fill_value=0).reset_index()
    health.columns = ["stock_status", "products"]
    fig = px.pie(health, names="stock_status", values="products", hole=0.55,
                 color="stock_status",
                 color_discrete_map={"Healthy": "#16A34A", "Low Stock": "#F59E0B", "Out of Stock": "#DC2626"})
    fig.update_layout(margin=dict(t=15, b=10), legend_title_text="")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Top-selling products")
    top_sellers = filtered.nlargest(10, "units_sold").sort_values("units_sold")
    fig = px.bar(top_sellers, x="units_sold", y="product_name", orientation="h",
                 color="units_sold", labels={"units_sold": "Units sold", "product_name": "Product"})
    fig.update_layout(coloraxis_showscale=False, xaxis_title="Units sold", yaxis_title="", margin=dict(t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Inventory value by category")
    value_by_category = filtered.groupby("category", as_index=False)["inventory_value"].sum().sort_values("inventory_value", ascending=False)
    fig = px.bar(value_by_category, x="category", y="inventory_value",
                 labels={"category": "Category", "inventory_value": "Inventory value (₹)"},
                 color="inventory_value")
    fig.update_layout(coloraxis_showscale=False, xaxis_title="", yaxis_title="Value (₹)", margin=dict(t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("🚨 Products requiring attention")
attention = filtered[filtered["stock_status"] != "Healthy"].copy()
if attention.empty:
    st.success("No low-stock or out-of-stock products in the current selection.")
else:
    attention = attention.sort_values(["stock_status", "stock", "product_name"])
    st.dataframe(
        attention[["product_id", "product_name", "category", "stock", "reorder_point",
                   "stock_status", "reorder_quantity", "supplier", "lead_time_days"]],
        use_container_width=True, hide_index=True,
        column_config={
            "stock": st.column_config.NumberColumn("Current stock", format="%d"),
            "reorder_quantity": st.column_config.NumberColumn("Suggested reorder", format="%d"),
            "lead_time_days": st.column_config.NumberColumn("Lead time (days)", format="%d"),
        }
    )

st.subheader("📋 Inventory details")
display_cols = ["product_id", "product_name", "category", "supplier", "stock",
                "reorder_point", "stock_status", "unit_cost", "inventory_value",
                "units_sold", "sales_revenue", "last_restocked"]
st.dataframe(
    filtered[display_cols].sort_values("product_name"),
    use_container_width=True, hide_index=True,
    column_config={
        "unit_cost": st.column_config.NumberColumn("Unit cost", format="₹%.2f"),
        "inventory_value": st.column_config.NumberColumn("Inventory value", format="₹%.2f"),
        "sales_revenue": st.column_config.NumberColumn("Sales revenue", format="₹%.2f"),
        "last_restocked": st.column_config.DateColumn("Last restocked", format="DD MMM YYYY"),
    }
)

st.divider()
st.subheader("⬇️ Download reports")
c1, c2, c3 = st.columns(3)
with c1:
    csv_all = filtered.to_csv(index=False).encode("utf-8")
    st.download_button("Download filtered inventory", csv_all, "filtered_inventory_report.csv", "text/csv", use_container_width=True)
with c2:
    reorder = filtered[filtered["reorder_quantity"] > 0][
        ["product_id", "product_name", "category", "supplier", "stock", "reorder_point",
         "reorder_quantity", "unit_cost", "lead_time_days"]
    ]
    st.download_button("Download reorder report", reorder.to_csv(index=False).encode("utf-8"),
                       "reorder_recommendations.csv", "text/csv", use_container_width=True)
with c3:
    summary = filtered.groupby("category", as_index=False).agg(
        products=("product_id", "count"),
        units_in_stock=("stock", "sum"),
        units_sold=("units_sold", "sum"),
        inventory_value=("inventory_value", "sum"),
        sales_revenue=("sales_revenue", "sum"),
    )
    st.download_button("Download category summary", summary.to_csv(index=False).encode("utf-8"),
                       "category_summary.csv", "text/csv", use_container_width=True)

st.caption("Reorder suggestion = max((2 × reorder point) − current stock, 0). This is a simple planning heuristic, not an automatic purchase order.")
st.caption("Portfolio demo dataset: synthetic sample data. Replace it with verified business data before making operational decisions.")
