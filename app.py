import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# -----------------------------------------------------------
# Page config
# -----------------------------------------------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------
# Custom styling
# -----------------------------------------------------------
st.markdown(
    """
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        * { font-family: 'Inter', sans-serif; }
        .stApp { background: #0b0f19; color: #f8fafc; }
        #stMainMenu, footer { visibility: hidden; }
        header[data-testid="stHeader"] { background: transparent; }

        .block-container { padding-top: 1.5rem; max-width: 1350px; }

        section[data-testid="stSidebar"] {
            background: #0f172a;
            border-right: 1px solid #1e293b;
        }
        section[data-testid="stSidebar"] .stMarkdown h2, 
        section[data-testid="stSidebar"] .stMarkdown h4 {
            color: #f8fafc;
        }

        /* KPI Card styling */
        .kpi-card {
            background: #151e2e;
            border-radius: 16px;
            padding: 1.4rem;
            box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
            border: 1px solid #222f44;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .kpi-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.3);
        }
        .kpi-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.6rem;
        }
        .kpi-label {
            font-size: 0.8rem; font-weight: 600; color: #94a3b8;
            text-transform: uppercase; letter-spacing: 0.05em;
        }
        .kpi-icon-badge {
            background: #1e293b;
            width: 32px;
            height: 32px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.1rem;
        }
        .kpi-value { font-size: 1.9rem; font-weight: 800; color: #ffffff; line-height: 1.1; }
        .kpi-sub { font-size: 0.78rem; font-weight: 500; margin-top: 0.5rem; color: #94a3b8; }
        .kpi-up { color: #34d399; font-weight: 600; }
        .kpi-down { color: #f87171; font-weight: 600; }

        .section-header {
            font-size: 1.15rem; font-weight: 700; color: #f8fafc;
            margin: 2rem 0 0.8rem 0;
            border-left: 4px solid #6366f1;
            padding-left: 0.75rem;
        }
        .modebar { display: none !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------
# Generate sample data (self-contained demo)
# -----------------------------------------------------------
@st.cache_data
def load_data() -> pd.DataFrame:
    rng = np.random.default_rng(42)
    regions = ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East & Africa"]
    catalog = {
        "Electronics": ["Wireless Headphones", "Smart Watch", "4K Monitor", "Bluetooth Speaker", "USB-C Hub"],
        "Furniture": ["Ergonomic Chair", "Standing Desk", "Bookshelf", "Office Lamp", "Filing Cabinet"],
        "Office Supplies": ["Notebook Set", "Premium Pens", "Sticky Notes", "Desk Organizer", "Paper Clips"],
        "Software": ["Productivity Suite", "Design Software", "Antivirus License", "Cloud Storage", "VPN Service"],
    }
    categories = list(catalog.keys())
    dates = pd.date_range("2022-01-01", "2024-12-31", periods=1200)
    rows = []
    for d in dates:
        cat = categories[rng.integers(len(categories))]
        prod = catalog[cat][rng.integers(5)]
        region = regions[rng.integers(len(regions))]
        qty = int(rng.integers(1, 13))
        unit = rng.uniform(20, 600)
        sales = round(qty * unit, 2)
        profit = round(sales * rng.uniform(0.08, 0.42), 2)
        rows.append([d, region, cat, prod, sales, profit, qty])
    df = pd.DataFrame(rows, columns=["Order Date", "Region", "Category", "Product", "Sales", "Profit", "Quantity"])
    df["Year_Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    return df.sort_values("Order Date").reset_index(drop=True)


df = load_data()

# -----------------------------------------------------------
# Formatters
# -----------------------------------------------------------
def fmt_currency(v: float) -> str:
    return "${:,.0f}".format(v)


def fmt_pct(v: float) -> str:
    return "{:.1f}%".format(v)


# -----------------------------------------------------------
# Plotly theme
# -----------------------------------------------------------
PALETTE = ["#6366f1", "#8b5cf6", "#3b82f6", "#06b6d4", "#a78bfa", "#f472b6", "#34d399"]
BASE_LAYOUT = dict(
    font=dict(family="Inter, sans-serif", color="#94a3b8", size=12),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color="#94a3b8")),
)


def style_axes(fig, grid=True):
    fig.update_xaxes(showline=False, tickfont=dict(size=11, color="#64748b"),
                     gridcolor="#1e293b" if grid else "rgba(0,0,0,0)")
    fig.update_yaxes(showline=False, tickfont=dict(size=11, color="#64748b"),
                     gridcolor="#1e293b" if grid else "rgba(0,0,0,0)", zeroline=False)
    return fig


def kpi_card(label, value, delta=None, icon=""):
    delta_html = ""
    if delta is not None:
        cls = "kpi-up" if delta >= 0 else "kpi-down"
        arrow = "▲" if delta >= 0 else "▼"
        delta_html = f'<div class="kpi-sub"><span class="{cls}">{arrow} {abs(delta):.1f}%</span> vs prev. period</div>'
    
    html_content = (
        f'<div class="kpi-card">'
        f'<div class="kpi-header">'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-icon-badge">{icon}</div>'
        f'</div>'
        f'<div class="kpi-value">{value}</div>'
        f'{delta_html}'
        f'</div>'
    )
    st.markdown(html_content, unsafe_allow_html=True)


# -----------------------------------------------------------
# Sidebar filters
# -----------------------------------------------------------
with st.sidebar:
    st.markdown("## 📊 Sales Dashboard")
    st.markdown("---")

    st.markdown("#### 🗓️ Date Range")
    d_min, d_max = df["Order Date"].min().date(), df["Order Date"].max().date()
    date_range = st.date_input("Select period", value=(d_min, d_max), min_value=d_min, max_value=d_max)

    st.markdown("#### 🌍 Region")
    region_sel = st.multiselect("Region", sorted(df["Region"].unique()))

    st.markdown("#### 📂 Category")
    cat_sel = st.multiselect("Category", sorted(df["Category"].unique()))

    st.markdown("#### 🛒 Product")
    prod_sel = st.multiselect("Product", sorted(df["Product"].unique()))


# -----------------------------------------------------------
# Apply filters
# -----------------------------------------------------------
mask = pd.Series([True] * len(df), index=df.index)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_d, end_d = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
    mask &= (df["Order Date"] >= start_d) & (df["Order Date"] <= end_d)
if region_sel:
    mask &= df["Region"].isin(region_sel)
if cat_sel:
    mask &= df["Category"].isin(cat_sel)
if prod_sel:
    mask &= df["Product"].isin(prod_sel)

fdf = df[mask].copy()

if fdf.empty:
    st.warning("No data matches the selected filters. Please adjust your selection.")
    st.stop()


# -----------------------------------------------------------
# KPIs (current vs previous period)
# -----------------------------------------------------------
total_revenue = fdf["Sales"].sum()
total_profit = fdf["Profit"].sum()
total_orders = fdf.shape[0]
profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0


def prev_metrics():
    if not isinstance(date_range, tuple) or len(date_range) != 2:
        return {}
    span = (end_d - start_d).days + 1
    prev_end = start_d - pd.Timedelta(days=1)
    prev_start = prev_end - pd.Timedelta(days=span - 1)
    pdf = df[(df["Order Date"] >= prev_start) & (df["Order Date"] <= prev_end)]
    if region_sel:
        pdf = pdf[pdf["Region"].isin(region_sel)]
    if cat_sel:
        pdf = pdf[pdf["Category"].isin(cat_sel)]
    if prod_sel:
        pdf = pdf[pdf["Product"].isin(prod_sel)]
    if pdf.empty:
        return {}
    rev = pdf["Sales"].sum()
    return {"revenue": rev, "profit": pdf["Profit"].sum(), "orders": pdf.shape[0],
            "margin": (pdf["Profit"].sum() / rev * 100) if rev else 0}


prev = prev_metrics()


def delta(curr, key):
    if not prev or prev.get(key, 0) == 0:
        return None
    return (curr - prev[key]) / prev[key] * 100


# -----------------------------------------------------------
# Header + KPI row
# -----------------------------------------------------------
st.markdown(
    "<h1 style='font-size:1.7rem;font-weight:800;color:#ffffff;margin-bottom:0;'>Sales Performance Overview</h1>"
    "<p style='color:#94a3b8;font-size:0.9rem;margin-top:0.2rem;'>Revenue, profit & order analytics</p>",
    unsafe_allow_html=True,
)

c1, c2, c3, c4 = st.columns(4)
with c1:
    kpi_card("Total Revenue", fmt_currency(total_revenue), delta(total_revenue, "revenue"), "💰")
with c2:
    kpi_card("Total Profit", fmt_currency(total_profit), delta(total_profit, "profit"), "📈")
with c3:
    kpi_card("Total Orders", f"{total_orders:,}", delta(total_orders, "orders"), "🧾")
with c4:
    kpi_card("Profit Margin", fmt_pct(profit_margin), delta(profit_margin, "margin"), "🎯")

# -----------------------------------------------------------
# Chart row 1 — Monthly trend + Region
# -----------------------------------------------------------
st.markdown('<div class="section-header">📈 Sales Trends & Regional Breakdown</div>', unsafe_allow_html=True)

col_a, col_b = st.columns([1.4, 1])

with col_a:
    monthly = fdf.groupby("Year_Month").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")).reset_index()
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=monthly["Year_Month"], y=monthly["Sales"], mode="lines+markers", name="Revenue",
        line=dict(color="#6366f1", width=3.5, shape="spline"),
        marker=dict(size=6, color="#6366f1"),
        hovertemplate="<b>%{x|%b %Y}</b><br>Revenue: %{y:$,.0f}<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=monthly["Year_Month"], y=monthly["Profit"], mode="lines+markers", name="Profit",
        line=dict(color="#a78bfa", width=3.5, shape="spline"),
        marker=dict(size=6, color="#a78bfa"),
        hovertemplate="<b>%{x|%b %Y}</b><br>Profit: %{y:$,.0f}<extra></extra>",
    ))
    fig.update_layout(**BASE_LAYOUT, margin=dict(l=40, r=20, t=40, b=40), hovermode="x unified")
    st.plotly_chart(style_axes(fig), use_container_width=True)

with col_b:
    region_sales = fdf.groupby("Region")["Sales"].sum().sort_values().reset_index()
    fig = px.bar(region_sales, x="Sales", y="Region", orientation="h",
                 color="Region", color_discrete_sequence=PALETTE)
    fig.update_traces(hovertemplate="<b>%{y}</b><br>Sales: %{x:$,.0f}<extra></extra>", marker_line_width=0)
    fig.update_layout(**BASE_LAYOUT, margin=dict(l=130, r=20, t=10, b=10), showlegend=False)
    st.plotly_chart(style_axes(fig, grid=False), use_container_width=True)

# -----------------------------------------------------------
# Chart row 2 — Top products + Category donut
# -----------------------------------------------------------
st.markdown('<div class="section-header">🏆 Top Products & Category Mix</div>', unsafe_allow_html=True)

col_c, col_d = st.columns([1.4, 1])

with col_c:
    top = fdf.groupby("Product")["Sales"].sum().nlargest(10).sort_values().reset_index()
    fig = px.bar(top, x="Sales", y="Product", orientation="h",
                 color="Sales", color_continuous_scale=["#1e293b", "#6366f1", "#a78bfa"])
    fig.update_traces(hovertemplate="<b>%{y}</b><br>Sales: %{x:$,.0f}<extra></extra>", marker_line_width=0)
    fig.update_layout(**BASE_LAYOUT, margin=dict(l=140, r=20, t=10, b=10), showlegend=False, coloraxis_showscale=False)
    st.plotly_chart(style_axes(fig, grid=False), use_container_width=True)

with col_d:
    cat_profit = fdf.groupby("Category")["Profit"].sum().reset_index()
    fig = px.pie(cat_profit, values="Profit", names="Category", hole=0.62,
                 color="Category", color_discrete_sequence=PALETTE)
    fig.update_traces(
        hovertemplate="<b>%{label}</b><br>Profit: %{value:$,.0f}<br>Share: %{percent}<extra></extra>",
        textinfo="percent", textfont_size=12,
        marker=dict(line=dict(color="#ffffff", width=3)),
    )
    fig.update_layout(**BASE_LAYOUT, margin=dict(l=20, r=20, t=30, b=20))
    st.plotly_chart(fig, use_container_width=True)
