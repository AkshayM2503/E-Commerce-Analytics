
import os
from html import escape
from urllib.parse import quote_plus

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine, text

st.set_page_config(page_title="E-Commerce Sales & Profitability Analytics",
                   page_icon="📊", layout="wide")

NAVY, TEAL, GREEN, AMBER = "#142B4A", "#237A8B", "#4C9F70", "#E5A33D"
INK, MUTED, GRID, WHITE = "#142B4A", "#64748B", "#E7EAF0", "#FFFFFF"

st.markdown(f"""
<style>
:root {{ color-scheme: light; }}
.stApp {{ background:#F5F7FA !important; color:#142B4A !important; font-family:"Segoe UI",Arial,sans-serif; }}
/* Blend the application header into the canvas. */
[data-testid="stHeader"] {{ background:#F5F7FA !important; }}
[data-testid="stToolbar"] {{ background:transparent !important; }}
[data-testid="stSidebar"] {{ background:#FFFFFF !important; border-right:1px solid #D9DEE7; }}
[data-testid="stSidebar"] * {{ color:#142B4A; }}
[data-testid="stSidebar"] [role="radiogroup"] label {{ color:#64748B !important; font-size:.88rem; }}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {{ color:#142B4A !important; font-weight:700; }}
.block-container {{ max-width:1600px; padding-top:1.15rem; padding-bottom:1.5rem; }}
.dashboard-header {{ text-align:center; padding:5px 8px 15px; margin-bottom:8px; }}
.dashboard-header h1 {{ color:{NAVY} !important; font-size:1.72rem; font-weight:750; margin:0 0 8px; }}
.dashboard-header p {{ text-align:left; color:#526174 !important; font-size:.92rem; margin:0; }}
.kpi-grid {{ display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:20px; margin:0 0 24px; padding:0 3px 4px; }}
.kpi-card {{ background:transparent; border:0; border-radius:0; padding:14px 12px; height:112px; box-sizing:border-box; box-shadow:4px 5px 7px rgba(37,36,35,.40); display:flex; flex-direction:column; justify-content:center; text-align:center; min-width:0; }}
.kpi-label {{ color:{NAVY}; font-size:.78rem; font-weight:500; min-height:2.5em; display:flex; align-items:center; justify-content:center; margin-top:8px; line-height:1.25; }}
.kpi-value {{ color:{NAVY}; font-size:clamp(1rem,1.55vw,1.65rem); font-weight:700; font-variant-numeric:tabular-nums; white-space:nowrap; line-height:1.2; }}
@media (max-width:1000px) {{ .kpi-grid {{ grid-template-columns:repeat(2,minmax(0,1fr)); }} }}
@media (max-width:480px) {{ .kpi-grid {{ grid-template-columns:1fr; }} }}
.insight-box {{ background:transparent; border:0; border-radius:0; padding:15px 0; color:#142B4A; font-size:.86rem; line-height:1.65; }}
[data-testid="stPlotlyChart"] {{ background:transparent !important; }}
.insight-box h3 {{ color:{NAVY}; margin:0 0 10px; font-size:1rem; }}
h1,h2,h3,h4,p,label,.stCaption {{ color:#142B4A; }}
[data-testid="stDataFrame"] {{ border:1px solid #333333; border-radius:7px; overflow:hidden; }}
.stButton > button {{ border-radius:7px; border:1px solid #D1D5DB; background:#FFFFFF; color:{NAVY}; font-weight:600; }}
.stButton > button:hover {{ border-color:{TEAL}; color:{TEAL}; }}
hr {{ border-color:#D9DEE7; }}
</style>
""", unsafe_allow_html=True)


def db_url():
    if "DATABASE_URL" in st.secrets:
        return st.secrets["DATABASE_URL"]
    if os.getenv("DATABASE_URL"):
        return os.getenv("DATABASE_URL")
    def setting(k, default=""):
        return st.secrets.get(k, os.getenv(k, default))
    user, password = setting("PGUSER", "postgres"), setting("PGPASSWORD", "")
    host, port = setting("PGHOST", "localhost"), setting("PGPORT", "5432")
    database = setting("PGDATABASE", "ecommerce_analytics")
    return (f"postgresql+psycopg2://{quote_plus(str(user))}:"
            f"{quote_plus(str(password))}@{host}:{port}/{database}")


@st.cache_resource
def engine():
    return create_engine(db_url(), pool_pre_ping=True)


@st.cache_data(ttl=300, show_spinner="Loading PostgreSQL data...")
def load_raw():
    queries = {
        "fact": "SELECT * FROM public.vw_fact_sales",
        "product": "SELECT * FROM public.vw_dim_product",
        "customer": "SELECT * FROM public.vw_dim_customer",
        "date": "SELECT * FROM public.vw_dim_date",
        "country": "SELECT * FROM public.vw_dim_country",
        "cost": """SELECT UPPER(BTRIM("StockCode")) AS product_key,
                   assumed_unit_cost, "StandardDescription", assumption_basis,
                   cost_model_version
                   FROM public.product_cost_assumptions"""
    }
    with engine().connect() as conn:
        return {k: pd.read_sql(text(q), conn) for k, q in queries.items()}


def key(s):
    return s.astype("string").str.strip().str.upper()


def prepare(raw):
    f, p, cu, dt, co, cost = (raw[k].copy() for k in
                              ["fact", "product", "customer", "date", "country", "cost"])
    expected = {
        "fact": (f, ["invoice_number","product_key","customer_key","date_key",
                     "country_key","quantity","line_amount","transaction_type"]),
        "product": (p, ["product_key","product_name","product_category"]),
        "date": (dt, ["date_key"]),
        "country": (co, ["country_key","country_name"]),
        "cost": (cost, ["product_key","assumed_unit_cost"]),
    }
    for name, (frame, cols) in expected.items():
        missing = [c for c in cols if c not in frame.columns]
        if missing:
            raise ValueError(f"{name} is missing columns: {missing}. Found: {list(frame.columns)}")

    f["product_key"], p["product_key"], cost["product_key"] = (
        key(f["product_key"]), key(p["product_key"]), key(cost["product_key"]))
    f["customer_key"] = pd.to_numeric(f["customer_key"], errors="coerce").fillna(0)
    f["quantity"] = pd.to_numeric(f["quantity"], errors="coerce").fillna(0)
    f["line_amount"] = pd.to_numeric(f["line_amount"], errors="coerce").fillna(0)
    cost["assumed_unit_cost"] = pd.to_numeric(cost["assumed_unit_cost"], errors="coerce")
    f["date_key"] = pd.to_datetime(f["date_key"], errors="coerce").dt.date
    dt["date_key"] = pd.to_datetime(dt["date_key"], errors="coerce").dt.date

    f = f.merge(p[["product_key","product_name","product_category"]],
                on="product_key", how="left", validate="many_to_one")
    f = f.merge(co[["country_key","country_name"]], on="country_key",
                how="left", validate="many_to_one")
    date_cols = [c for c in ["date_key","month_year","year_month_sort"] if c in dt.columns]
    f = f.merge(dt[date_cols].drop_duplicates("date_key"), on="date_key",
                how="left", validate="many_to_one")
    f["product_name"] = f["product_name"].fillna("Unknown Product")
    f["product_category"] = f["product_category"].fillna("Other / Investigate")
    f["country_name"] = f["country_name"].fillna("Unknown")
    f["invoice_number"] = f["invoice_number"].astype("string")

    sales = f[f.transaction_type.eq("Merchandise Sale")].copy()
    canc = f[f.transaction_type.eq("Cancellation")].copy()
    gross = float(sales.line_amount.sum())
    cancel_value = float(-canc.line_amount.sum())
    net = gross - cancel_value
    invoice_ids = int(sales.invoice_number.nunique())
    id_sales = sales[sales.customer_key.ne(0)]
    id_invoice_ids = int(id_sales.invoice_number.nunique())
    customers_n = int(id_sales.customer_key.nunique())

    cust = (id_sales.groupby("customer_key", as_index=False)
            .agg(gross_sales=("line_amount","sum"),
                 sale_invoice_ids=("invoice_number","nunique")))
    cust["avg_invoice"] = cust.gross_sales / cust.sale_invoice_ids.replace(0, np.nan)
    cust["customer_type"] = np.where(cust.sale_invoice_ids.gt(1), "Repeat", "One-Time")
    repeat_n = int(cust.sale_invoice_ids.gt(1).sum())
    onetime_n = int(cust.sale_invoice_ids.eq(1).sum())
    repeat_rate = repeat_n / customers_n if customers_n else 0
    avg_spend = float(id_sales.line_amount.sum()) / customers_n if customers_n else 0

    ps = (sales.groupby("product_key", as_index=False)
          .agg(gross_sales=("line_amount","sum"), units=("quantity","sum")))
    pc = (canc.groupby("product_key", as_index=False)
          .agg(cancellation_value=("line_amount", lambda x: -x.sum())))
    # Start from the product dimension so cancellation-only products are not
    # lost from the Top 10 cancellation visual.
    ps = p[["product_key","product_name","product_category"]].merge(
        ps, on="product_key", how="left"
    ).merge(pc, on="product_key", how="left")
    ps["net_sales"] = ps.gross_sales.fillna(0) - ps.cancellation_value.fillna(0)
    ps = ps[ps[["gross_sales","cancellation_value"]].notna().any(axis=1)].copy()

    cs = (sales.groupby(["country_key","country_name"], as_index=False)
          .agg(gross_sales=("line_amount","sum"),
               sale_invoice_ids=("invoice_number","nunique")))
    cc = (canc.groupby(["country_key","country_name"], as_index=False)
          .agg(cancellation_value=("line_amount", lambda x: -x.sum())))
    cs = cs.merge(cc, on=["country_key","country_name"], how="left")
    cs["cancellation_value"] = cs.cancellation_value.fillna(0)
    cs["net_sales"] = cs.gross_sales - cs.cancellation_value
    cs["avg_invoice"] = cs.gross_sales / cs.sale_invoice_ids.replace(0, np.nan)
    cs["cancellation_ratio"] = cs.cancellation_value / cs.gross_sales.replace(0, np.nan)

    covered = sales.merge(cost[["product_key","assumed_unit_cost"]],
                          on="product_key", how="inner", validate="many_to_one")
    covered["cogs"] = covered.quantity * covered.assumed_unit_cost
    covered_sales = float(covered.line_amount.sum())
    cogs = float(covered.cogs.sum())
    profit = covered_sales - cogs
    margin = profit / covered_sales if covered_sales else 0
    coverage = covered_sales / gross if gross else 0
    prof = (covered.groupby(["product_key","product_name"], as_index=False)
            .agg(covered_sales=("line_amount","sum"), cogs=("cogs","sum")))
    prof = prof.merge(cost[["product_key","assumed_unit_cost"]].drop_duplicates("product_key"),
                      on="product_key", how="left", validate="one_to_one")
    prof["profit"] = prof.covered_sales - prof.cogs
    prof["margin"] = prof.profit / prof.covered_sales.replace(0, np.nan)

    if "month_year" not in sales.columns:
        sales["date_key"] = pd.to_datetime(sales.date_key)
        sales["month_year"] = sales.date_key.dt.strftime("%b %Y")
        sales["year_month_sort"] = sales.date_key.dt.strftime("%Y-%m")
    monthly = (sales.groupby(["year_month_sort","month_year"], as_index=False)
               .line_amount.sum().rename(columns={"line_amount":"gross_sales"})
               .sort_values("year_month_sort"))
    category = (sales.groupby("product_category", as_index=False).line_amount.sum()
                .rename(columns={"line_amount":"gross_sales"})
                .sort_values("gross_sales", ascending=False))
    uk = cs[cs.country_name.eq("United Kingdom")]
    return {
        "sales":sales,"products":ps,"countries":cs,"customers":cust,"profitability":prof,
        "monthly":monthly,"categories":category,"gross":gross,"cancel":cancel_value,
        "net":net,"invoice_ids":invoice_ids,"ident_invoice_ids":id_invoice_ids,
        "customer_n":customers_n,"repeat_n":repeat_n,"onetime_n":onetime_n,
        "repeat_rate":repeat_rate,"avg_spend":avg_spend,
        "units":float(sales.quantity.sum()),"country_n":int(co.country_key.nunique()),
        "uk_share":float(uk.gross_sales.sum()/gross) if gross else 0,
        "top5_share":float(cs.nlargest(5,"gross_sales").gross_sales.sum()/gross) if gross else 0,
        "uk_invoice_share":(
            float(sales.loc[sales.country_name.eq("United Kingdom"), "invoice_number"].nunique()
                  / invoice_ids) if invoice_ids else 0
        ),
        "covered_sales":covered_sales,"cogs":cogs,"profit":profit,"margin":margin,
        "coverage":coverage
    }


def gbp(x): return f"£{x:,.2f}"
def num(x): return f"{x:,.0f}"
def pct(x): return f"{x:.2%}"


def header(title, subtitle):
    st.markdown(f'<div class="dashboard-header"><h1>{title}</h1><p>{subtitle}</p></div>',
                unsafe_allow_html=True)


def kpis(items):
    from html import escape
    cards = "".join(
        f'<div class="kpi-card"><div class="kpi-value">{escape(str(value))}</div>'
        f'<div class="kpi-label">{escape(str(label))}</div></div>'
        for label, value in items
    )
    st.markdown(f'<div class="kpi-grid">{cards}</div>', unsafe_allow_html=True)


def fig_style(fig, height=300):
    fig.update_layout(
        template="plotly_white", height=height,
        margin=dict(l=18, r=22, t=48, b=24),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Segoe UI, Arial", color="#142B4A", size=11),
        title=dict(font=dict(size=14, color=NAVY, family="Segoe UI, Arial"),
                   x=.02, xanchor="left"),
        legend=dict(orientation="h", y=-.22, x=0,
                    font=dict(size=10, color="#526174")),
        hoverlabel=dict(bgcolor="#FFFFFF", bordercolor="#D9DEE7",
                        font=dict(family="Segoe UI, Arial", color="#142B4A", size=11))
    )
    fig.update_xaxes(title_text=None, showgrid=True, gridcolor="#E9EDF2", zeroline=False,
                     tickfont=dict(color="#64748B", size=10),
                     title_font=dict(color="#64748B", size=10), linecolor="#E1E5EB")
    fig.update_yaxes(title_text=None, showgrid=False, zeroline=False,
                     tickfont=dict(color="#64748B", size=10),
                     title_font=dict(color="#64748B", size=10), linecolor="#E1E5EB",
                     automargin=True)
    return fig


def bar_money(df, x, y, title, color=TEAL, height=300):
    df = df.copy()
    df[y] = df[y].map(lambda v: str(int(v)) if y == "customer_key" else str(v))
    fig = px.bar(df, x=x, y=y, orientation="h", title=title)
    fig.update_yaxes(type="category", categoryorder="array", categoryarray=df[y].tolist())
    fig.update_traces(marker_color=color, texttemplate="£%{x:,.0f}",
                      textposition="outside", cliponaxis=False,
                      textfont=dict(color="#142B4A", size=10),
                      hovertemplate="%{y}<br>Value: £%{x:,.2f}<extra></extra>")
    fig.update_xaxes(tickprefix="£", tickformat=",.0f", range=[0, max(float(df[x].max()), 1)*1.32])
    fig.update_yaxes(automargin=True)
    st.plotly_chart(fig_style(fig,height),use_container_width=True,
                    theme=None, config={"displayModeBar":False})


def table(df, money_cols=(), pct_cols=(), int_cols=(), height=330, totals=None):
    # HTML table gives exact header/stripe/footer styling independent of Streamlit theme.
    numeric = set(money_cols) | set(pct_cols) | set(int_cols)
    def fmt(c, v):
        if pd.isna(v): return ""
        if c in money_cols: return gbp(v)
        if c in pct_cols: return pct(v)
        if c == "Customer ID": return str(int(v))
        if c in int_cols: return num(v)
        return str(v)
    def cell(c, v):
        return '<td class="' + ('numeric' if c in numeric else '') + '">' + escape(fmt(c,v)) + '</td>'
    heads = ''.join('<th>'+escape(str(c))+'</th>' for c in df.columns)
    rows = ''.join('<tr>'+''.join(cell(c,v) for c,v in zip(df.columns,row))+'</tr>' for row in df.itertuples(index=False,name=None))
    totals = totals or {}
    foot = '<tr>'+''.join('<td>Total</td>' if i==0 else cell(c,totals.get(c,np.nan)) for i,c in enumerate(df.columns))+'</tr>'
    st.markdown(f"""<style>
    .pbi-table-wrap {{max-height:{height}px;overflow:auto;border:1px solid #D0D5DB;}}
    .pbi-table {{border-collapse:separate;border-spacing:0;width:100%;font-family:Segoe UI,Arial,sans-serif;font-size:13px;color:#252423;}}
    .pbi-table th {{position:sticky;top:0;z-index:2;background:#142B4A;color:white;font-weight:700;text-align:left;border-bottom:2px solid #3498DB;border-right:1px solid #53677F;padding:6px;white-space:nowrap;}}
    .pbi-table td {{padding:4px 6px;border-bottom:1px solid #D0D5DB;border-right:1px solid #D0D5DB;white-space:nowrap;color:#252423;}}
    .pbi-table tbody tr:nth-child(odd) td {{background:#FFFFFF;}}
    .pbi-table tbody tr:nth-child(even) td {{background:#EAEAEA;}}
    .pbi-table th:last-child, .pbi-table td:last-child {{border-right:0;}}
    .pbi-table .numeric {{text-align:right;font-variant-numeric:tabular-nums;}}
    .pbi-table tfoot td {{position:sticky;bottom:0;background:#F5F7FA;border-top:2px solid #3498DB;border-bottom:0;font-weight:700;z-index:1;}}
    </style><div class="pbi-table-wrap"><table class="pbi-table"><thead><tr>{heads}</tr></thead><tbody>{rows}</tbody><tfoot>{foot}</tfoot></table></div>""",unsafe_allow_html=True)


def executive(d):
    header("E-Commerce Sales & Profitability Overview",
           "Sales performance | December 2010 – December 2011")
    kpis([("Gross Sales",gbp(d["gross"])),("Net Sales",gbp(d["net"])),
          ("Identifiable Sale Invoice IDs",num(d["ident_invoice_ids"])),
          ("Purchasing Customers",num(d["customer_n"]))])
    # Keep headings outside Plotly so its SVG cannot clip them.
    st.markdown(
        '<div style="padding:8px 0 0; font-family:Segoe UI,Arial,sans-serif;">'
        '<div style="font-size:20px;line-height:1.4;color:#142B4A;">'
        'Monthly Gross Merchandise Sales</div>'
        '<div style="font-size:12px;line-height:1.5;color:#605E5C;">'
        'December 2011 is partial; dataset ends on 9 December 2011</div></div>',
        unsafe_allow_html=True)
    fig=px.line(d["monthly"],x="month_year",y="gross_sales",markers=True)
    fig_style(fig,180)
    fig.update_traces(line=dict(color=TEAL,width=3),
                      marker=dict(size=9,color="#3498DB",symbol="circle"),
                      mode="lines+markers",
                      hovertemplate="%{x}<br>Gross sales: £%{y:,.2f}<extra></extra>")
    fig.update_yaxes(tickmode="array", tickvals=[1000000,2000000],
                     ticktext=["£1M","£2M"], range=[400000,2100000],
                     showgrid=True, gridcolor="#DCE1E7", griddash="dot",
                     showline=False, ticks="", tickfont=dict(color="#605E5C",size=12))
    fig.update_xaxes(type="category", tickmode="array",
                     tickvals=d["monthly"]["month_year"].tolist(),
                     tickangle=0, showgrid=False, showline=False, ticks="",
                     tickfont=dict(color="#605E5C",size=12))
    fig.update_layout(title_text=None, margin=dict(l=35,r=18,t=12,b=38))
    st.plotly_chart(fig,use_container_width=True,
                    theme=None, config={"displayModeBar":False})
    a,b=st.columns(2,gap="medium")
    with a:
        c=d["countries"].nlargest(10,"gross_sales").sort_values("gross_sales")
        bar_money(c,"gross_sales","country_name","Sales by Country – Top 10",height=280)
    with b:
        p=d["products"].query("product_category == 'Physical Product'").nlargest(
            10,"gross_sales").sort_values("gross_sales")
        bar_money(p,"gross_sales","product_name","Top Products by Gross Sales – Top 10",height=280)
    st.markdown(f"""
    <div class="insight-box"><h3>Key Business Insights</h3>
    <b>Sales concentration:</b> The UK contributes approximately {pct(d['uk_share'])}
    of total gross merchandise sales.<br>
    <b>Top-performing product:</b> Regency Cakestand 3 Tier leads product sales with
    approximately £174,157 in gross sales.<br>
    <b>Customer retention:</b> {pct(d['repeat_rate'])} of identifiable purchasing
    customers made purchases across more than one sale invoice.<br>
    <b>Cancellations:</b> Cancellation value is approximately
    {pct(d['cancel']/d['gross'] if d['gross'] else 0)} of gross merchandise sales.
    This is a cancellation-value ratio, not a confirmed product return rate.<br>
    <b>Data limitation:</b> December 2011 contains data only through 9 December.</div>
    """,unsafe_allow_html=True)


def product_page(d):
    header("Product Performance Analysis",
           "Product revenue, sales volume and cancellation analysis")
    kpis([("Gross Sales (All Categories)",gbp(d["gross"])),
          ("Gross Units Sold (All Categories)",num(d["units"])),
          ("Cancellation Value (All Categories)",gbp(d["cancel"])),
          ("Cancellation Ratio (All Categories)",pct(d["cancel"]/d["gross"] if d["gross"] else 0))])
    a,b=st.columns(2,gap="medium")
    with a:
        colors={"Physical Product":"#237A8B", "Fees, Charges and Adjustments":"#3498DB",
                "Other / Investigate":"#D65A9E", "Gift Vouchers":"#142B4A", "Samples":"#E5A33D"}
        fig=px.pie(d["categories"],names="product_category",values="gross_sales",
                   hole=.52,title="Product Category Revenue",color="product_category",color_discrete_map=colors)
        total = d["categories"]["gross_sales"].sum()
        for trace in fig.data:
            labels = []
            for value in trace.values:
                share = value / total if total else 0
                labels.append(f"£{value/1_000_000:.2f}M ({share:.2%})" if share >= .01 else "")
            trace.update(text=labels, textinfo="text", textposition="outside",
                         outsidetextfont=dict(color="#605E5C", size=12),
                         hovertemplate="%{label}<br>£%{value:,.2f}<br>%{percent:.2%}<extra></extra>")
        fig_style(fig,310)
        fig.update_layout(legend=dict(orientation="v",x=1,y=1,xanchor="right",yanchor="top", title=dict(text="product_category")))
        fig.update_traces(domain=dict(x=[0,.58]))
        st.plotly_chart(fig,use_container_width=True,theme=None,config={"displayModeBar":False})
    with b:
        p=d["products"].query("product_category == 'Physical Product'").nlargest(
            10,"cancellation_value").sort_values("cancellation_value")
        bar_money(p,"cancellation_value","product_name",
                  "Cancellation Value by Product – Top 10",AMBER,310)
    p=d["products"].query("product_category == 'Physical Product'").sort_values(
        "gross_sales",ascending=False)
    st.subheader("Product Performance Details")
    table(p[["product_name","product_category","gross_sales","units",
             "cancellation_value","net_sales"]].rename(columns={
        "product_name":"Product Name","product_category":"Product Category",
        "gross_sales":"Gross Sales","units":"Units Sold",
        "cancellation_value":"Cancellation Value","net_sales":"Net Sales"}),
        ["Gross Sales","Cancellation Value","Net Sales"],int_cols=["Units Sold"],height=310, totals={"Gross Sales":p.gross_sales.sum(),"Units Sold":p.units.sum(),"Cancellation Value":p.cancellation_value.sum(),"Net Sales":p.gross_sales.sum()-p.cancellation_value.sum()})


def customer_page(d):
    header("Customer Analytics & Retention",
           "Customer purchasing behaviour, retention and value analysis")
    kpis([("Identifiable Purchasing Customers",num(d["customer_n"])),
          ("Repeat Customers",num(d["repeat_n"])),
          ("Repeat Customer Rate",pct(d["repeat_rate"])),
          ("Average Customer Spend",gbp(d["avg_spend"]))])
    a,b=st.columns(2,gap="medium")
    with a:
        types=pd.DataFrame({"Customer Type":["Repeat Customers","One-Time Customers"],
                            "Customers":[d["repeat_n"],d["onetime_n"]]})
        fig=px.pie(types,names="Customer Type",values="Customers",hole=.52,
                   title="Repeat vs One-Time Customers",
                   color="Customer Type",
                   color_discrete_map={"Repeat Customers":TEAL,"One-Time Customers":AMBER})
        fig.update_traces(
            textposition="outside", texttemplate="%{value:,.0f} (%{percent:.2%})",
            outsidetextfont=dict(color="#605E5C", size=12),
            marker=dict(line=dict(color="#252423", width=1.2)),
            sort=False, direction="clockwise", rotation=0,
            domain=dict(x=[.10,.66], y=[.12,.88])
        )
        fig_style(fig,310)
        fig.update_layout(
            legend=dict(orientation="v", x=.73, y=.96, xanchor="left", yanchor="top",
                        title=dict(text="Customer Type", font=dict(color="#605E5C", size=12)),
                        font=dict(color="#605E5C", size=11), traceorder="normal"),
            margin=dict(l=20,r=15,t=48,b=20)
        )
        st.plotly_chart(fig,use_container_width=True,
                        theme=None, config={"displayModeBar":False})
    with b:
        c=d["customers"].nlargest(10,"gross_sales").sort_values("gross_sales")
        bar_money(c,"gross_sales","customer_key","Top 10 Customers by Gross Sales",height=310)
    c=d["customers"].sort_values("gross_sales",ascending=False)
    st.subheader("Customer Performance Details")
    table(c[["customer_key","gross_sales","sale_invoice_ids","avg_invoice",
             "customer_type"]].rename(columns={
        "customer_key":"Customer ID","gross_sales":"Gross Sales",
        "sale_invoice_ids":"Sale Invoice IDs","avg_invoice":"Average Sale Invoice Value",
        "customer_type":"Customer Type"}),
        ["Gross Sales","Average Sale Invoice Value"],
        int_cols=["Customer ID","Sale Invoice IDs"],height=310, totals={"Gross Sales":c.gross_sales.sum(),"Sale Invoice IDs":d["ident_invoice_ids"],"Average Sale Invoice Value":c.gross_sales.sum()/d["ident_invoice_ids"] if d["ident_invoice_ids"] else np.nan})


def geography_page(d):
    header("Geographic Sales Performance",
           "Country-level revenue distribution, market concentration and cancellation analysis")
    kpis([("Countries Served",num(d["country_n"])),
          ("UK Gross Sales Share",pct(d["uk_share"])),
          ("Top 5 Country Sales Share",pct(d["top5_share"])),
          ("UK Share of All Sale Invoice IDs",pct(d["uk_invoice_share"]))])
    a,b=st.columns(2,gap="medium")
    with a:
        c=d["countries"].nlargest(10,"avg_invoice").sort_values("avg_invoice")
        bar_money(c,"avg_invoice","country_name",
                  "Top 10 Countries by Average Sale Invoice Value",TEAL,310)
    with b:
        c=d["countries"].nlargest(10,"cancellation_ratio").sort_values("cancellation_ratio")
        fig=px.bar(c,x="cancellation_ratio",y="country_name",orientation="h",
                   title="Top 10 Countries by Cancellation Value Ratio")
        fig.update_traces(marker_color=AMBER, texttemplate="%{x:.2%}",
                          textposition="outside", cliponaxis=False,
                          textfont=dict(color="#142B4A",size=10))
        fig.update_xaxes(range=[0,max(float(c.cancellation_ratio.max()),.01)*1.25])
        fig.update_xaxes(tickformat=".0%", tickfont=dict(color="#475569"))
        st.plotly_chart(fig_style(fig,310),use_container_width=True,
                        theme=None, config={"displayModeBar":False})
    c=d["countries"].sort_values("gross_sales",ascending=False)
    st.subheader("Country Performance Details")
    table(c[["country_name","gross_sales","net_sales","sale_invoice_ids",
             "avg_invoice","cancellation_ratio"]].rename(columns={
        "country_name":"Country","gross_sales":"Gross Sales","net_sales":"Net Sales",
        "sale_invoice_ids":"Sale Invoice IDs","avg_invoice":"Average Sale Invoice Value",
        "cancellation_ratio":"Cancellation Value Ratio"}),
        ["Gross Sales","Net Sales","Average Sale Invoice Value"],
        ["Cancellation Value Ratio"],["Sale Invoice IDs"],310, totals={"Gross Sales":d["gross"],"Net Sales":d["net"],"Sale Invoice IDs":d["invoice_ids"],"Average Sale Invoice Value":d["gross"]/d["invoice_ids"] if d["invoice_ids"] else np.nan,"Cancellation Value Ratio":d["cancel"]/d["gross"] if d["gross"] else np.nan})


def profitability_page(d):
    header("Product Profitability Analysis",
           "Estimated gross profit, product cost assumptions and profitability sensitivity analysis")
    kpis([("Estimated Gross Profit",gbp(d["profit"])),("Estimated COGS",gbp(d["cogs"])),
          ("Estimated Gross Margin",pct(d["margin"])),("Gross Sales Covered",pct(d["coverage"]))])
    a,b=st.columns(2,gap="medium")
    with a:
        p=d["profitability"].nlargest(10,"profit").sort_values("profit")
        bar_money(p,"profit","product_name","Top 10 Products by Estimated Gross Profit",TEAL,310)
    with b:
        sc=pd.DataFrame({"Scenario":["Optimistic (50% Cost)","Baseline (60% Cost)",
                                    "Conservative (70% Cost)"],
                         "Cost %":[.5,.6,.7]})
        sc["Estimated Gross Profit"]=d["covered_sales"]-d["cogs"]*sc["Cost %"]/.6
        fig=px.bar(sc,x="Scenario",y="Estimated Gross Profit",title=
                   "Estimated Profit Under Different Cost Scenarios",
                   color="Scenario",color_discrete_map={
                       "Optimistic (50% Cost)":TEAL,"Baseline (60% Cost)":NAVY,
                       "Conservative (70% Cost)":AMBER})
        fig.update_traces(texttemplate="£%{y:,.0f}",textposition="outside",cliponaxis=False, textfont=dict(color="#142B4A",size=11))
        fig.update_yaxes(range=[0,max(float(sc["Estimated Gross Profit"].max()),1)*1.2])
        fig.update_layout(showlegend=False)
        fig.update_xaxes(title_text=None)
        fig.update_yaxes(tickprefix="£",tickformat=",.0f")
        st.plotly_chart(fig_style(fig,310),use_container_width=True,
                        theme=None, config={"displayModeBar":False})
    p=d["profitability"].sort_values("profit",ascending=False)
    st.subheader("Product Profitability Details")
    table(p[["product_name","covered_sales","assumed_unit_cost","cogs","profit","margin"]]
          .rename(columns={"product_name":"Product Name","covered_sales":"Covered Gross Sales",
          "assumed_unit_cost":"Assumed Unit Cost","cogs":"Estimated COGS",
          "profit":"Estimated Gross Profit","margin":"Estimated Gross Margin"}),
          ["Covered Gross Sales","Assumed Unit Cost","Estimated COGS","Estimated Gross Profit"],
          ["Estimated Gross Margin"],height=245, totals={"Covered Gross Sales":d["covered_sales"],"Estimated COGS":d["cogs"],"Estimated Gross Profit":d["profit"],"Estimated Gross Margin":d["margin"]})
    st.caption("Methodology: Estimated profitability is based on illustrative unit-cost "
               "assumptions for 20 selected products, covering 11.36% of gross merchandise "
               "sales. These estimates are not actual accounting profit and exclude shipping, "
               "operating expenses, taxes and other costs.")


def main():
    st.sidebar.markdown(f"<h2 style='color:{NAVY}'>E-Commerce Analytics</h2>"
                        "<p style='color:#64748B;font-size:.82rem'>Sales & Profitability Dashboard</p>",
                        unsafe_allow_html=True)
    page=st.sidebar.radio("DASHBOARD PAGES",["Executive Overview","Product Performance",
        "Customer Analytics","Geographic Analytics","Profitability Analysis"])
    st.sidebar.divider()
    st.sidebar.caption("Data source: PostgreSQL · UCI Online Retail")
    try:
        d=prepare(load_raw())
    except Exception as e:
        st.error("Unable to load the dashboard from PostgreSQL.")
        st.markdown("Check that PostgreSQL is running, the `ecommerce_analytics` database "
                    "exists, and all six required views/tables are present in the `public` schema.")
        with st.expander("Technical details"):
            st.exception(e)
        st.stop()
    {"Executive Overview":executive,"Product Performance":product_page,
     "Customer Analytics":customer_page,"Geographic Analytics":geography_page,
     "Profitability Analysis":profitability_page}[page](d)


if __name__ == "__main__":
    main()
