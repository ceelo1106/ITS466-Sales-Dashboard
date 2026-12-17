"""
Summit & Stream Outfitters - STARTER dashboard (course project).

Run:  streamlit run app.py
Works: sidebar slicers, KPI cards, weekly trend with event bands, stacked column, master table.
TODO (yours): bar chart, scatter, choropleth, layout polish, your own ideas.
Snippets for the TODO items are in the project instruction document.
"""
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Summit & Stream Dashboard", layout="wide")
# Reduce unnecessary space at the top
st.markdown("""
<style>
    .block-container {
        padding-top: 1rem;
    }
    [data-testid="stSidebarContent"] {
        padding-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)
st.title("Summit & Stream Outfitters")
st.caption("Sales Performance Dashboard | Use the filters to explore the data.")

# ------------------------------------------------------------------ 1. DATA
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "DataViz_Midterm_Synthetic_Dataset.xlsx"

@st.cache_data                      # read the Excel file ONCE, not on every click
def load_data():
    sheets = pd.read_excel(
        DATA_FILE,
        sheet_name=["Transactions", "Customers", "State_Data", "Events"],
        dtype={"FIPS": str},        # keep the leading zero in state codes
    )
    return (sheets["Transactions"], sheets["Customers"],
            sheets["State_Data"], sheets["Events"])

tx, customers, states, events = load_data()
# Add customer segments to transaction data
tx = tx.merge(
    customers[["CustomerID", "Segment"]],
    on="CustomerID",
    how="left"
)

tx["Segment"] = tx["Segment"].fillna("Unknown")

# ------------------------------------------------------------------ 2. SLICERS (sidebar)
st.sidebar.header("Filters")

def slicer(label, series, key):
    """Multi-select that starts with everything selected."""
    options = sorted(series.dropna().unique().tolist())
    return st.sidebar.multiselect(label, options, default=options, key=key)


# Reset filter functionality
def reset_filters():
    st.session_state["f_year"] = sorted(tx["Year"].dropna().unique().tolist())
    st.session_state["f_region"] = sorted(tx["Region"].dropna().unique().tolist())
    st.session_state["f_category"] = sorted(tx["Category"].dropna().unique().tolist())
    st.session_state["f_channel"] = sorted(tx["Channel"].dropna().unique().tolist())
   # st.session_state["f_segment"] = sorted(customers["Segment"].dropna().unique().tolist())
    st.session_state["f_segment"] = sorted(tx["Segment"].dropna().unique().tolist())


st.sidebar.button("Reset filters", on_click=reset_filters)

years = slicer("Year", tx["Year"], "f_year")
regions = slicer("Region", tx["Region"], "f_region")
categories = slicer("Category", tx["Category"], "f_category")
channels = slicer("Channel", tx["Channel"], "f_channel")
#segments = slicer("Customer segment", customers["Segment"], "f_segment")
segments = slicer("Customer segment", tx["Segment"], "f_segment")

#st.sidebar.caption("Customer segment applies to the Customers tab only.")


# ------------------------------------------------------------------ 3. FILTER
mask = (
    tx["Year"].isin(years)
    & tx["Region"].isin(regions)
    & tx["Category"].isin(categories)
    & tx["Channel"].isin(channels)
    & tx["Segment"].isin(segments)
)
df = tx[mask]                       # every chart and the table use df

if df.empty:                        # handle "nothing selected" gracefully
    st.warning("No data for this combination of filters. Widen your selection.")
    st.stop()

# ------------------------------------------------------------------ 4. KPI CARDS
revenue = df["Revenue"].sum()
profit = df["Profit"].sum()
margin = profit / revenue if revenue else 0
orders = len(df)
return_rate = (df["Returned"] == "Yes").mean()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Revenue", f"${revenue / 1_000_000:,.2f}M",
          help=f"Exact revenue: ${revenue:,.2f}")

k2.metric("Profit", f"${profit / 1_000_000:,.2f}M",
          help=f"Exact profit: ${profit:,.2f}")

k3.metric("Profit margin", f"{margin:.1%}")
k4.metric("Orders", f"{orders:,}")
k5.metric("Return rate", f"{return_rate:.1%}")
# ------------------------------------------------------------------ 5. CHARTS
# colour-blind-safe palette (Okabe-Ito)
PALETTE = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9", "#D55E00"]

def style(fig, title):
    fig.update_layout(
        title=dict(text=title, x=0, font=dict(size=16)),
        template="simple_white", font=dict(size=13),
        margin=dict(l=10, r=10, t=60, b=10),
        legend=dict(orientation="h", y=1.12, title_text=""),
    )
    return fig

# weekly revenue is easier to read than 1,000+ noisy daily points
weekly = (df.set_index("Date")["Revenue"].resample("W").sum().reset_index())
fig_trend = px.line(weekly, x="Date", y="Revenue", color_discrete_sequence=[PALETTE[0]])
fig_trend.update_yaxes(title="Weekly revenue ($)", tickformat="$,.0f")
fig_trend.update_xaxes(title="")

# shade promotion / disruption windows from the Events sheet
ev = events.copy()
ev["Start"] = pd.to_datetime(ev["Start"])
ev["End"] = pd.to_datetime(ev["End"])
ev = ev[ev["Start"].dt.year.isin(years)]
for _, e in ev.iterrows():
    fig_trend.add_vrect(x0=e["Start"], x1=e["End"] + pd.Timedelta(days=1),
                        fillcolor="#999999", opacity=0.15, line_width=0)

#style(fig_trend, "Weekly revenue (shaded = promotions / outage)")
style(fig_trend, "Weekly revenue trend")
fig_trend.update_layout(height=350)

df = df.assign(YearQuarter=df["Year"].astype(str) + "-" + df["Quarter"])
mix = df.groupby(["YearQuarter", "Category"], as_index=False)["Revenue"].sum()

fig_mix = px.bar(
    mix, x="YearQuarter", y="Revenue", color="Category", barmode="stack",
    category_orders={"Category": ["Apparel", "Footwear", "Equipment",
                                  "Accessories", "Nutrition"]},
    color_discrete_sequence=PALETTE,
)
fig_mix.update_yaxes(title="Revenue ($)", tickformat="$,.0f")
fig_mix.update_xaxes(title="", tickangle=-45)
style(fig_mix, "Quarterly revenue by category")
fig_mix.update_layout(height=400, 
                      legend=dict(y=-0.35),
                      margin=dict(b=100))

# Profit margin by subcategory
sub = df.groupby("Subcategory").agg(
    Revenue=("Revenue", "sum"),
    Profit=("Profit", "sum")
)

sub["Margin"] = sub["Profit"] / sub["Revenue"]
sub = sub.sort_values("Margin").reset_index()
overall = df["Profit"].sum() / df["Revenue"].sum()

fig_bar = px.bar(
    sub,
    x="Margin",
    y="Subcategory",
    orientation="h",
    color_discrete_sequence=[PALETTE[0]],
    text=sub["Margin"].map("{:.0%}".format)
)

fig_bar.add_vline(
    x=overall,
    line_dash="dash",
    line_color="#E69F00",
    line_width=3,
    opacity=1,
    layer="above"
)

fig_bar.update_xaxes(
    title="Profit margin",
    tickformat=".0%",
    rangemode="tozero"
)

fig_bar.update_yaxes(title="")
style(fig_bar, "Profit margin by subcategory")

fig_bar.update_layout(height=400)

fig_bar.update_traces(textposition="outside", cliponaxis=False)
#style(fig_bar, "Profit margin by subcategory (dashed = overall)")

# Customer scatterplot - Section S8
cust = customers[
    customers["CustomerID"].isin(df["CustomerID"])
   # & customers["Segment"].isin(segments)
]

fig_scatter = px.scatter(
    cust,
    x="Annual_Income_K",
    y="Total_Spend",
    color="Segment",
    opacity=0.45,
    log_x=True,
    log_y=True,
    color_discrete_map={
    "Casual": PALETTE[0],
    "Enthusiast": PALETTE[1],
    "Pro": PALETTE[2]
},
    hover_data=["CustomerID", "Orders"]
)

fig_scatter.update_xaxes(
    title="Annual income ($ thousands, log scale)"
)

fig_scatter.update_yaxes(
    title="Total spend ($, log scale)"
)

style(fig_scatter, "Income vs. lifetime spend by segment")
# Choropleth map - Section S9
by_state = (
    df.groupby("State", as_index=False)["Revenue"].sum()
    .rename(columns={"State": "Abbrev"})
    .merge(
        states[["Abbrev", "State", "Population_2023_M"]],
        on="Abbrev"
    )
)

pop_k = by_state["Population_2023_M"] * 1000

by_state["Revenue per 1,000 residents"] = (
    by_state["Revenue"] / pop_k
)

fig_map = px.choropleth(
    by_state,
    locations="Abbrev",
    locationmode="USA-states",
    scope="usa",
    color="Revenue per 1,000 residents",
    hover_name="State",
    color_continuous_scale="Blues"
)

fig_map.update_layout(
    margin=dict(l=0, r=0, t=50, b=0)
)

style(fig_map, "Revenue per 1,000 residents")
# Improve map size and color legend
fig_map.update_layout(
    height=350,
    margin=dict(l=10, r=10, t=40, b=60),
    coloraxis_colorbar=dict(
        orientation="h",
        title=dict(
            text="Revenue per 1,000 residents ($)",
            side="top"
        ),
        len=0.65,
        thickness=15,
        x=0.5,
        xanchor="center",
        y=0,
        yanchor="top",
        tickangle=0,
        tickformat="$,.0f"
    )
)

fig_map.update_geos(
    bgcolor="rgba(0,0,0,0)",
    projection_scale=1.20
)
# TODO: fig_bar (snippet S10), fig_scatter (S11), fig_map (S12)

# ------------------------------------------------------------------ 6. LAYOUT
tab_overview, tab_products, tab_customers, tab_data = st.tabs(
    ["Overview", "Product Analysis", "Customers", "Data Table"]
)

with tab_overview:
    st.subheader("Regional performance summary")

    summary = df.groupby("Region").agg(
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Revenue", "size")
    )

    summary["Profit Margin"] = summary["Profit"] / summary["Revenue"]
    summary["Return Rate"] = df["Returned"].eq("Yes").groupby(df["Region"]).mean()

    st.dataframe(
        summary.style.format({
            "Revenue": "${:,.2f}",
            "Profit": "${:,.2f}",
            "Orders": "{:,}",
            "Profit Margin": "{:.1%}",
            "Return Rate": "{:.1%}"
        })
    )

    left, right = st.columns(2)

    with left:
        st.plotly_chart(fig_trend)
        st.caption("Shaded areas indicate promotions and outages.")

    with right:
        st.plotly_chart(fig_map)


with tab_products:
    left, right = st.columns(2)

    with left:
        st.plotly_chart(fig_mix)

    with right:
        st.plotly_chart(fig_bar)
        st.caption(
            f"Orange dashed line: overall profit margin ({overall:.1%})."
        )
with tab_customers:
    if cust.empty:
        st.warning("No customers match the selected filters.")
    else:
        st.write(f"{len(cust):,} customers match the selected filters.")
        st.plotly_chart(fig_scatter)

    st.caption(
        "Shows lifetime spending for customers matching the selected filters."
    )

with tab_data:
    all_cols = list(df.columns)
    shown = st.multiselect(
        "Columns to show", all_cols,
        default=all_cols, key="f_cols"
    )

    if not shown:
        st.warning("Please select at least one column.")
    else:
        table = df[shown]

        if "Date" in shown:
            table = table.sort_values("Date", ascending=False)

        st.write(f"{len(table):,} rows match the current filters")
        st.dataframe(table, hide_index=True)

        st.download_button(
            "Download filtered data (CSV)",
            data=table.to_csv(index=False).encode("utf-8"),
            file_name="filtered_transactions.csv",
            mime="text/csv",
        )