# =========================================================
# EUROPEAN CENTRAL BANK
# CUSTOMER RETENTION ANALYTICS DASHBOARD
# STREAMLIT WEB APPLICATION — 4-TAB LAYOUT
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


def module_header(icon, label, title):
    st.markdown(
        f"""
    <div class="module-header">
        <span class="module-icon">{icon}</span>
        <div class="module-text">
            <div class="module-label">{label}</div>
            <div class="module-title">{title}</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def sub_header(icon, title, tag=None):
    tag_html = f'<span class="sub-tag">{tag}</span>' if tag else ""
    st.markdown(
        f"""
    <div class="sub-header">
        <span class="sub-icon">{icon}</span>
        <span class="sub-title">{title}</span>
        {tag_html}
    </div>
    """,
        unsafe_allow_html=True,
    )


def chart_title(text):
    st.markdown(
        f"""
    <div class="chart-title-strip">{text}</div>
    """,
        unsafe_allow_html=True,
    )


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="ECB · Customer Retention Dashboard", layout="wide", page_icon="🏦"
)

# =========================================================
# PROFESSIONAL CSS STYLING — ECB OFFICIAL THEME
# =========================================================

st.markdown(
    """
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.stApp { background-color: #F0F4F8; }

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #001A57 0%, #003299 100%);
    border-right: 1px solid #0040CC;
}
[data-testid="stSidebar"] * { color: #CBD5E1 !important; }
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] .stSlider label {
    color: #94A3B8 !important;
    font-size: 0.78rem; font-weight: 500;
    text-transform: uppercase; letter-spacing: 0.07em;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #F1F5F9 !important;
    font-size: 0.9rem; font-weight: 600;
    text-transform: uppercase; letter-spacing: 0.1em;
    border-bottom: 1px solid #0040CC;
    padding-bottom: 0.5rem; margin-bottom: 1rem;
}

.block-container { padding: 2rem 2.5rem 3rem 2.5rem; max-width: 1400px; }

/* ── Dashboard hero header ── */
.dash-hero {
    background: linear-gradient(135deg, #0D2137 0%, #1A3A5C 60%, #1E5799 100%);
    border-radius: 14px;
    padding: 2.2rem 2.8rem;
    margin-bottom: 0.5rem;
    display: flex;
    align-items: center;
    gap: 1.2rem;
    box-shadow: 0 4px 20px rgba(13,33,55,0.18);
}

/* ── LEVEL 1: Module Header (big, top of tab) ── */
.module-header {
    display: flex;
    align-items: center;
    gap: 0.85rem;
    background: linear-gradient(135deg, #001A57 0%, #003299 100%);
    border-radius: 12px;
    padding: 1.1rem 1.6rem;
    margin: 0 0 1.4rem 0;
    box-shadow: 0 3px 14px rgba(0,50,153,0.18);
    border-left: 5px solid #FFD700;
}
.module-header .module-icon {
    font-size: 1.6rem;
}
.module-header .module-text .module-label {
    font-size: 0.68rem;
    font-weight: 600;
    color: #93C5FD;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-bottom: 0.15rem;
}
.module-header .module-text .module-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #FFFFFF;
    letter-spacing: -0.01em;
}

/* ── LEVEL 2: Sub-Analysis Header (medium, inside a tab) ── */
.sub-header {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    background: #FFFFFF;
    border-left: 4px solid #003299;
    border-radius: 0 8px 8px 0;
    padding: 0.7rem 1.2rem;
    margin: 1.6rem 0 1rem 0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}
.sub-header .sub-icon {
    font-size: 1.15rem;
}
.sub-header .sub-title {
    font-size: 0.92rem;
    font-weight: 600;
    color: #001A57;
}
.sub-header .sub-tag {
    margin-left: auto;
    font-size: 0.65rem;
    font-weight: 600;
    color: #003299;
    background: #EFF4FF;
    border: 1px solid #C7D9FF;
    border-radius: 12px;
    padding: 0.2rem 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

/* ── LEVEL 3: Chart Title strip (small, directly above a chart) ── */
.chart-title-strip {
    font-size: 0.78rem;
    font-weight: 600;
    color: #475569;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    margin: 0 0 0.6rem 0.2rem;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}
.chart-title-strip::before {
    content: '';
    width: 4px;
    height: 4px;
    border-radius: 50%;
    background: #FFD700;
}


                       
.dash-hero h1 { margin:0; font-size:1.75rem; font-weight:700; color:#FFFFFF; letter-spacing:-0.01em; }
.dash-hero p  { margin:0.25rem 0 0 0; font-size:0.88rem; color:#94C5F8; font-weight:400; }
.dash-hero .badge {
    background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.2);
    border-radius: 20px; padding: 0.3rem 0.9rem;
    font-size: 0.75rem; color: #CBE8FF; font-weight: 500; white-space: nowrap;
}

/* ── OFFICIAL TAB STYLING ── */
[data-testid="stTabList"] {
    background: #FFFFFF;
    border-radius: 12px 12px 0 0;
    padding: 0 0.5rem;
    border-bottom: 2px solid #003299;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    gap: 0.2rem;
}
[data-testid="stTabList"] button {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    color: #64748B !important;
    text-transform: uppercase !important;
    letter-spacing: 0.07em !important;
    padding: 0.9rem 1.5rem !important;
    border: none !important;
    border-radius: 10px 10px 0 0 !important;
    background: transparent !important;
    transition: all 0.2s ease !important;
}
[data-testid="stTabList"] button:hover {
    color: #003299 !important;
    background: rgba(0,50,153,0.05) !important;
}
[data-testid="stTabList"] button[aria-selected="true"] {
    color: #003299 !important;
    background: #F0F4F8 !important;
    border-bottom: 3px solid #FFD700 !important;
}
[data-testid="stTabPanel"] {
    background: #F0F4F8;
    border-radius: 0 0 12px 12px;
    padding: 1.5rem 0 0 0;
}

.section-header {
    display: flex; align-items: center; gap: 0.75rem;
    background: #FFFFFF; border-left: 4px solid #003299;
    border-radius: 0 10px 10px 0; padding: 0.85rem 1.4rem;
    margin: 0 0 1.2rem 0; box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}
.section-header span.icon { font-size: 1.4rem; }
.section-header span.title {
    font-size: 1.05rem; font-weight: 600; color: #001A57; letter-spacing: -0.01em;
}

.kpi-card {
    background: #FFFFFF; border-radius: 12px;
    padding: 1.25rem 1.4rem 1.1rem 1.4rem;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    border-top: 3px solid #003299;
    height: 100%; position: relative; overflow: hidden;
}
.kpi-card::after {
    content: ''; position: absolute; bottom: -18px; right: -18px;
    width: 70px; height: 70px; border-radius: 50%;
    background: rgba(0,50,153,0.05);
}
.kpi-card .kpi-label {
    font-size: 0.72rem; font-weight: 600; color: #64748B;
    text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.55rem;
}
.kpi-card .kpi-value {
    font-size: 1.8rem; font-weight: 700; color: #001A57;
    line-height: 1; letter-spacing: -0.02em;
}
.kpi-card .kpi-sub { font-size: 0.72rem; color: #94A3B8; margin-top: 0.45rem; font-weight: 400; }

.kpi-card.accent-green  { border-top-color: #059669; }
.kpi-card.accent-red    { border-top-color: #DC2626; }
.kpi-card.accent-amber  { border-top-color: #D97706; }
.kpi-card.accent-purple { border-top-color: #7C3AED; }
.kpi-card.accent-blue   { border-top-color: #003299; }
.kpi-card.accent-green  .kpi-value { color: #065F46; }
.kpi-card.accent-red    .kpi-value { color: #991B1B; }
.kpi-card.accent-amber  .kpi-value { color: #92400E; }
.kpi-card.accent-purple .kpi-value { color: #4C1D95; }

.chart-card {
    background: #FFFFFF; border-radius: 12px; padding: 1.4rem 1.6rem;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06); margin-bottom: 1.2rem;
}

.finding-box {
    background: #FFFFFF; border-radius: 12px; padding: 1.4rem 1.8rem;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05); margin-bottom: 1rem;
    border-left: 4px solid #003299; font-size: 0.9rem; color: #334155; line-height: 1.8;
}
.finding-box .finding-title {
    font-size: 0.78rem; font-weight: 700; color: #003299;
    text-transform: uppercase; letter-spacing: 0.09em; margin-bottom: 0.7rem;
}

.exec-card {
    background: linear-gradient(135deg, #001A57 0%, #003299 100%);
    border-radius: 14px; padding: 2rem 2.4rem; color: #E2EEF9;
    box-shadow: 0 4px 20px rgba(0,50,153,0.25);
    font-size: 0.92rem; line-height: 2; border-top: 3px solid #FFD700;
}
.exec-card h3 {
    color: #FFFFFF; font-size: 1rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.1em;
    margin-bottom: 1rem; border-bottom: 1px solid rgba(255,255,255,0.15); padding-bottom: 0.6rem;
}
.exec-card .exec-row { display: flex; gap: 0.5rem; align-items: flex-start; color: #CBD5E1; }
.exec-card .exec-row strong { color: #93C5FD; }
.exec-strategy {
    margin-top: 1rem; background: rgba(255,255,255,0.07); border-radius: 8px;
    padding: 0.9rem 1.2rem; font-size: 0.85rem; color: #BAE6FD;
    border: 1px solid rgba(255,255,255,0.1);
}

.insight-panel { background: #FFFFFF; border-radius: 12px; padding: 1.6rem 2rem; box-shadow: 0 2px 10px rgba(0,0,0,0.05); }
.insight-item {
    display: flex; align-items: flex-start; gap: 0.75rem;
    padding: 0.65rem 0; border-bottom: 1px solid #F1F5F9;
    font-size: 0.88rem; color: #334155;
}
.insight-item:last-child { border-bottom: none; }
.insight-dot { width: 8px; height: 8px; border-radius: 50%; background: #003299; flex-shrink: 0; margin-top: 0.35rem; }

.risk-chip {
    display: inline-flex; align-items: center; gap: 0.6rem;
    background: #FEF2F2; border: 1px solid #FECACA;
    border-radius: 10px; padding: 0.8rem 1.4rem; margin-bottom: 1rem;
}
.risk-chip .risk-number { font-size: 1.6rem; font-weight: 700; color: #991B1B; }
.risk-chip .risk-label {
    font-size: 0.78rem; color: #7F1D1D; font-weight: 500;
    text-transform: uppercase; letter-spacing: 0.07em;
}

.dash-footer {
    margin-top: 2.5rem; padding: 1.2rem 0;
    border-top: 2px solid #003299; text-align: center;
    font-size: 0.78rem; color: #64748B; letter-spacing: 0.04em;
}
.dash-footer strong { color: #001A57; }

.styled-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #CBD5E1, transparent);
    margin: 1.5rem 0; border: none;
}

.warn-banner {
    background: #FFFBEB; border: 1px solid #FCD34D; border-radius: 10px;
    padding: 1rem 1.4rem; color: #78350F; font-size: 0.88rem; font-weight: 500;
}

[data-testid="stMetric"] { display: none; }
hr { display: none; }

</style>
""",
    unsafe_allow_html=True,
)


# =========================================================
# LOAD DATASET
# =========================================================

df = pd.read_csv("European_Bank.csv")


# emppty data finding for finding box
def safe_get_value(df, filter_col, filter_val, value_col):
    """
    Safely retrieves a single value from a dataframe, returning
    None instead of crashing if the filtered row doesn't exist
    (e.g. because sidebar filters removed that category entirely).
    """
    match = df.loc[df[filter_col] == filter_val, value_col]
    return match.values[0] if not match.empty else None


# Dynamic findings of sticky analysis


def build_sticky_finding(filtered_df):
    """
    Calculates directly from filtered_df, completely avoiding
    any dependency on display-formatted strings like '<br>' labels.
    """

    sticky_mask = (filtered_df["IsActiveMember"] == 1) & (
        filtered_df["NumOfProducts"] >= 2
    )

    sticky_df = filtered_df[sticky_mask]
    nonsticky_df = filtered_df[~sticky_mask]

    if len(sticky_df) == 0 or len(nonsticky_df) == 0:
        return "📌 Insufficient data in current filter selection to compare segments."

    sticky_churn = round(sticky_df["Exited"].mean() * 100, 2)
    nonsticky_churn = round(nonsticky_df["Exited"].mean() * 100, 2)

    gap = round(nonsticky_churn - sticky_churn, 2)
    sticky_count = len(sticky_df)
    nonsticky_count = len(nonsticky_df)
    total = sticky_count + nonsticky_count
    sticky_share = round((sticky_count / total) * 100, 1) if total > 0 else 0

    if gap >= 25:
        impact_word = "dramatically"
    elif gap >= 10:
        impact_word = "significantly"
    elif gap > 0:
        impact_word = "modestly"
    else:
        impact_word = "not"

    finding_text = (
        f"📌 Sticky customers churn at <strong>{sticky_churn:.1f}%</strong> vs "
        f"<strong>{nonsticky_churn:.1f}%</strong> for non-sticky customers — "
        f"{impact_word} lower by <strong>{abs(gap):.1f} points</strong>. "
        f"Sticky customers make up <strong>{sticky_share:.1f}%</strong> "
        f"of the currently filtered customer base ({sticky_count:,} of {total:,})."
    )

    return finding_text


def build_sticky_finding(sticky_analysis):

    sticky_row = sticky_analysis[
        sticky_analysis["RetentionProfile"].str.contains(
            "Sticky<br>Customer", regex=False
        )
    ]
    nonsticky_row = sticky_analysis[
        sticky_analysis["RetentionProfile"].str.contains("Non-Sticky", regex=False)
    ]

    if sticky_row.empty or nonsticky_row.empty:
        return "📌 Insufficient data in current filter selection to compare segments."

    sticky_churn = sticky_row["ChurnRate"].values[0]
    nonsticky_churn = nonsticky_row["ChurnRate"].values[0]

    gap = round(nonsticky_churn - sticky_churn, 2)
    sticky_count = int(sticky_row["CustomerCount"].values[0])
    nonsticky_count = int(nonsticky_row["CustomerCount"].values[0])
    total = sticky_count + nonsticky_count
    sticky_share = round((sticky_count / total) * 100, 1) if total > 0 else 0

    if gap >= 25:
        impact_word = "dramatically"
    elif gap >= 10:
        impact_word = "significantly"
    else:
        impact_word = "modestly"

    finding_text = (
        f"📌 Sticky customers churn at <strong>{sticky_churn:.1f}%</strong> vs "
        f"<strong>{nonsticky_churn:.1f}%</strong> for non-sticky customers — "
        f"{impact_word} lower by <strong>{gap:.1f} points</strong>. "
        f"Sticky customers make up <strong>{sticky_share:.1f}%</strong> "
        f"of the currently filtered customer base ({sticky_count:,} of {total:,})."
    )

    return finding_text


# dynamic findings Function for relationship ananlysis


def build_relationship_finding(relationship_analysis):
    """
    Builds a fully dynamic finding sentence based on the CURRENT
    filtered data — every number and conclusion recalculates live.
    """

    # ── Core stats, recalculated from current filtered_df ──
    best_row = relationship_analysis.loc[relationship_analysis["ChurnRate"].idxmin()]
    worst_row = relationship_analysis.loc[relationship_analysis["ChurnRate"].idxmax()]

    churn_gap = round(worst_row["ChurnRate"] - best_row["ChurnRate"], 2)

    # ── Check if the relationship is actually monotonic (score↑ = churn↓) ──
    sorted_by_score = relationship_analysis.sort_values("RelationshipStrengthIndex")
    is_consistent = sorted_by_score["ChurnRate"].is_monotonic_decreasing

    # ── Dynamically choose wording based on gap SIZE ──
    if churn_gap >= 30:
        strength_word = "an extremely strong"
    elif churn_gap >= 15:
        strength_word = "a strong"
    elif churn_gap >= 5:
        strength_word = "a moderate"
    else:
        strength_word = "a weak"

    # ── Dynamically choose wording based on consistency ──
    if is_consistent:
        pattern_phrase = "Churn decreases consistently as the relationship score rises."
    else:
        pattern_phrase = (
            "The pattern is not fully consistent — some mid-tier scores deviate."
        )

    # ── Final sentence, built entirely from live numbers ──
    finding_text = (
        f"📈 There is {strength_word} relationship between score and churn — "
        f"a <strong>{churn_gap:.1f} percentage point</strong> gap between "
        f"<strong>{best_row['RelationshipLabel']}</strong> "
        f"({best_row['ChurnRate']:.1f}%) and "
        f"<strong>{worst_row['RelationshipLabel']}</strong> "
        f"({worst_row['ChurnRate']:.1f}%). {pattern_phrase}"
    )

    return finding_text


# Helper function for product utlization analysis three graphs breakdown panels


def render_breakdown_panel(
    data_df,
    label_col,
    value_col,
    count_col,
    panel_title,
    best_label,
    worst_label,
    best_val,
    worst_val,
    finding_text,
    panel_height=460,
):
    """
    Renders a right-side breakdown panel with mini progress bars
    + a key findings block. Fixed height matches the paired chart
    so left/right columns always line up visually.
    """

    rows_html = ""
    min_val = data_df[value_col].min()
    max_val = data_df[value_col].max()

    for _, row in data_df.sort_values(value_col).iterrows():
        bar_pct = min(int(row[value_col]), 100)
        val_disp = round(row[value_col], 1)
        count_disp = f"{int(row[count_col]):,}" if count_col else ""
        label_disp = row[label_col]

        if row[value_col] == min_val:
            color = "#059669"
        elif row[value_col] == max_val:
            color = "#DC2626"
        else:
            color = "#D97706"

        rows_html += (
            '<div style="margin-bottom:1.1rem;">'
            '<div style="display:flex;justify-content:space-between;'
            'font-size:0.78rem;font-weight:600;color:#334155;margin-bottom:0.3rem;">'
            f"<span>{label_disp}</span>"
            f'<span style="color:{color};">{val_disp}%</span>'
            "</div>"
            '<div style="background:#F1F5F9;border-radius:6px;height:8px;overflow:hidden;">'
            f'<div style="width:{bar_pct}%;background:{color};height:8px;border-radius:6px;"></div>'
            "</div>"
        )

        if count_col:
            rows_html += (
                f'<div style="font-size:0.7rem;color:#94A3B8;margin-top:0.2rem;">'
                f"{count_disp} customers</div>"
            )

        rows_html += "</div>"

    findings_html = (
        '<div style="margin-top:1.2rem;padding-top:0.8rem;border-top:1px solid #F1F5F9;">'
        '<div style="font-size:0.72rem;font-weight:700;color:#003299;'
        'text-transform:uppercase;letter-spacing:0.08em;margin-bottom:0.6rem;">📋 Key Findings</div>'
        '<div style="font-size:0.82rem;color:#334155;line-height:1.8;">'
        "✅ Lowest churn:<br>"
        f'<strong style="color:#065F46;">{best_label}</strong> — <strong>{best_val:.2f}%</strong><br><br>'
        "⚠ Highest churn:<br>"
        f'<strong style="color:#991B1B;">{worst_label}</strong> — <strong>{worst_val:.2f}%</strong><br><br>'
        f"{finding_text}"
        "</div>"
        "</div>"
    )

    # ── KEY FIX: fixed height + internal scroll + flex layout ──
    panel_html = (
        '<div style="background:#FFFFFF;border-radius:12px;padding:1.4rem 1.6rem;'
        "box-shadow:0 2px 12px rgba(0,0,0,0.06);"
        f"height:{panel_height}px;"
        "overflow-y:auto;"
        "display:flex;flex-direction:column;"
        'box-sizing:border-box;">'
        '<div style="font-size:0.72rem;font-weight:700;color:#003299;'
        "text-transform:uppercase;letter-spacing:0.09em;"
        'margin-bottom:1.2rem;padding-bottom:0.6rem;border-bottom:2px solid #F1F5F9;">'
        f" {panel_title}"
        "</div>" + rows_html + findings_html + "</div>"
    )

    st.markdown(panel_html, unsafe_allow_html=True)


# =========================================================
# DASHBOARD HERO HEADER
# =========================================================
st.markdown(
    """              

<div class="dash-hero">
    <div style="flex:1">
        <h1>🏦 Bank Customer Retention Analytics</h1>
        <p>European Bank · Customer Churn & Engagement Intelligence Dashboard</p>
    </div>
    <div class="badge">📊 Internship Project · Unified Mentor Pvt Ltd</div>
    <div class="badge">👤 Sanjoy Das</div>
</div>
""",
    unsafe_allow_html=True,
)

# =========================================================
# DATA PREPARATION
# =========================================================

high_balance = df["Balance"].quantile(0.75)
# st.write(df.shape)


def engagement_profile(row):

    if row["IsActiveMember"] == 1 and row["NumOfProducts"] >= 2:
        return "Active Engaged"

    elif row["IsActiveMember"] == 0 and row["NumOfProducts"] == 1:
        return "Inactive Disengaged"

    elif row["IsActiveMember"] == 1 and row["NumOfProducts"] == 1:
        return "Active Low Product"

    elif row["IsActiveMember"] == 0 and row["Balance"] > high_balance:
        return "Inactive High Balance"

    else:
        return "Other"


df["EngagementProfile"] = df.apply(engagement_profile, axis=1)


def product_type(x):

    if x == 1:
        return "Single Product"

    else:
        return "Multi Product"


df["ProductType"] = df["NumOfProducts"].apply(product_type)


def retention_profile(row):

    if row["IsActiveMember"] == 1 and row["NumOfProducts"] >= 2:
        return "Sticky Customer"

    else:
        return "Non-Sticky Customer"


def safe_series_difference(series, first_key, second_key):
    first = series.get(first_key)
    second = series.get(second_key)

    if first is None or second is None:
        return None

    return round(first - second, 2)


df["RetentionProfile"] = df.apply(retention_profile, axis=1)

df["RelationshipStrengthIndex"] = (
    df["IsActiveMember"]
    + (df["NumOfProducts"] >= 2).astype(int)
    + (df["Balance"] > high_balance).astype(int)
)

# =========================================================
# SIDEBAR FILTERS
# =========================================================


st.markdown(
    """
<style>

[data-testid="stSidebar"] > div:first-child {
    padding-top: 0rem;
}

.sidebar-logo {
    text-align:center;
    margin-bottom:0rem;
}

</style>
""",
    unsafe_allow_html=True,
)
st.markdown(
    """
<style>
section[data-testid="stSidebar"] div[data-testid="stSidebarContent"] {
    padding-top: 0rem;
}
</style>
""",
    unsafe_allow_html=True,
)
st.markdown(
    """
<style>

[data-testid="stSidebarContent"]{
    padding-top:-70rem;
    margin-top:-70px;
}

</style>
""",
    unsafe_allow_html=True,
)

st.sidebar.markdown('<div class="sidebar-logo">', unsafe_allow_html=True)

st.sidebar.image("logo.png", width=100)

st.sidebar.markdown("</div>", unsafe_allow_html=True)


st.sidebar.markdown(
    """
<div style="padding: 0.8rem 0 0.4rem 0;">
    <div style="text-align:center; margin-bottom:1rem; background:white;
                border-radius:8px; padding:0.6rem;">
        <img src="https://www.ecb.europa.eu/shared/img/logo/logo_name.en.svg"
             style="height:36px; max-width:100%;"
             onerror="this.style.display='none';">
    </div>
    <div style="font-size:1rem; font-weight:700; color:#F1F5F9;
                letter-spacing:0.06em; text-transform:uppercase;
                border-bottom:1px solid #0040CC; padding-bottom:0.6rem;
                margin-bottom:1rem;">
        ⚙ Dashboard Filters
    </div>
</div>
""",
    unsafe_allow_html=True,
)

engagement_filter = st.sidebar.multiselect(
    "Select Engagement Profile",
    options=df["EngagementProfile"].unique(),
    default=df["EngagementProfile"].unique(),
)

product_filter = st.sidebar.slider(
    "Select Number of Products",
    min_value=int(df["NumOfProducts"].min()),
    max_value=int(df["NumOfProducts"].max()),
    value=(int(df["NumOfProducts"].min()), int(df["NumOfProducts"].max())),
)

balance_filter = st.sidebar.slider(
    "Select Balance Range",
    min_value=float(df["Balance"].min()),
    max_value=float(df["Balance"].max()),
    value=(float(df["Balance"].min()), float(df["Balance"].max())),
)

salary_filter = st.sidebar.slider(
    "Select Salary Range",
    min_value=float(df["EstimatedSalary"].min()),
    max_value=float(df["EstimatedSalary"].max()),
    value=(float(df["EstimatedSalary"].min()), float(df["EstimatedSalary"].max())),
)

st.sidebar.markdown(
    """
<div style="margin-top:2rem; padding:0.9rem; background:rgba(255,255,255,0.07);
            border-radius:8px; border:1px solid rgba(255,255,255,0.1);
            font-size:0.73rem; color:#94A3B8; line-height:1.8;">
    <strong style="color:#FFD700;">🏦 European Central Bank</strong><br>
    <strong style="color:#CBD5E1;">Dataset:</strong> European Bank CSV<br>
    <strong style="color:#CBD5E1;">Reference:</strong> ecb.europa.eu
</div>
""",
    unsafe_allow_html=True,
)

# =========================================================
# FILTERED DATAFRAME
# =========================================================

filtered_df = df[
    (df["EngagementProfile"].isin(engagement_filter))
    & (df["NumOfProducts"] >= product_filter[0])
    & (df["NumOfProducts"] <= product_filter[1])
    & (df["Balance"] >= balance_filter[0])
    & (df["Balance"] <= balance_filter[1])
    & (df["EstimatedSalary"] >= salary_filter[0])
    & (df["EstimatedSalary"] <= salary_filter[1])
]

if filtered_df.empty:

    st.markdown(
        """
    <div class="warn-banner">
        ⚠ No customers match the selected filters. Please adjust the sidebar filters.
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.stop()

# =========================================================
# KPI CALCULATIONS  (computed once, shared across all tabs)
# =========================================================

total_customers = len(filtered_df)

churn_rate = round(filtered_df["Exited"].mean() * 100, 2)

active_retention = round(
    (1 - filtered_df[filtered_df["IsActiveMember"] == 1]["Exited"].mean()) * 100, 2
)

sticky_percent = round(
    (
        len(filtered_df[filtered_df["RetentionProfile"] == "Sticky Customer"])
        / len(filtered_df)
    )
    * 100,
    2,
)

engagement_retention = (
    1 - filtered_df.groupby("IsActiveMember")["Exited"].mean()
) * 100

if 0 in engagement_retention.index and 1 in engagement_retention.index:
    engagement_retention_ratio = round(
        engagement_retention[1] / engagement_retention[0], 2
    )
else:
    engagement_retention_ratio = "N/A"

product_depth_index = round(
    ((1 - filtered_df.groupby("NumOfProducts")["Exited"].mean()) * 100).mean(), 2
)

high_balance = df["Balance"].quantile(0.75)

premium_inactive = filtered_df[
    (filtered_df["Balance"] > high_balance) & (filtered_df["IsActiveMember"] == 0)
]

high_balance_disengagement_rate = (len(premium_inactive) / len(filtered_df)) * 100

credit_card_retention = (1 - filtered_df.groupby("HasCrCard")["Exited"].mean()) * 100

# credit_card_stickiness = round(credit_card_retention[1] - credit_card_retention[0], 2)

credit_card_stickiness = safe_series_difference(credit_card_retention, 1, 0)

avg_relationship_score = round(filtered_df["RelationshipStrengthIndex"].mean(), 2)

at_risk_customers = filtered_df[
    (filtered_df["Balance"] > high_balance) & (filtered_df["IsActiveMember"] == 0)
]

premium_count = len(at_risk_customers)

premium_percent = round(premium_count / len(filtered_df) * 100, 2)

overall_churn = round(filtered_df["Exited"].mean() * 100, 2)

overall_retention = round((1 - filtered_df["Exited"].mean()) * 100, 2)


# =========================================================
# KPI BANNER — ALWAYS VISIBLE ABOVE TABS
# =========================================================

st.markdown(
    """
<div class="section-header">
    <span class="icon">📌</span>
    <span class="title">Key Performance Indicators</span>
</div>
""",
    unsafe_allow_html=True,
)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Engagement Retention Ratio", engagement_retention_ratio)
    st.markdown(
        f"""
    <div class="kpi-card accent-blue">
        <div class="kpi-label">Engagement Retention Ratio</div>
        <div class="kpi-value">{engagement_retention_ratio}</div>
        <div class="kpi-sub">Active vs Inactive retention ratio</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col2:
    st.metric("Product Depth Index", f"{product_depth_index}%")
    st.markdown(
        f"""
    <div class="kpi-card accent-green">
        <div class="kpi-label">Product Depth<br> Index</div>
        <div class="kpi-value">{product_depth_index}%</div>
        <div class="kpi-sub">Avg retention across product tiers</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col3:
    st.metric("High Balance Disengagement Rate", high_balance_disengagement_rate)
    st.markdown(
        f"""
    <div class="kpi-card accent-red">
        <div class="kpi-label">High Balance Disengagement Rate</div>
        <div class="kpi-value">{round(high_balance_disengagement_rate, 2)}%</div>
        <div class="kpi-sub">Premium inactive customers share</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col4:
    st.metric("Credit Card Stickiness Score", f"{credit_card_stickiness}%")
    st.markdown(
        f"""
    <div class="kpi-card accent-amber">
        <div class="kpi-label">Credit Card Stickiness Score</div>
        <div class="kpi-value">{credit_card_stickiness}%</div>
        <div class="kpi-sub">Retention lift from credit card holding</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col5:
    st.metric("Relationship Strength Index", avg_relationship_score)
    st.markdown(
        f"""
    <div class="kpi-card accent-purple">
        <div class="kpi-label">Relationship Strength Index</div>
        <div class="kpi-value">{avg_relationship_score}</div>
        <div class="kpi-sub">Avg relationship depth score (0-3)</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

# =========================================================
# 4 OFFICIAL TABS
# =========================================================

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "Engagement vs Churn Overview",
        "Product Utilization Impact Analysis",
        "High-Value Disengagement Customer Detector",
        "Retention Strength Scoring Panels",
    ]
)

# =========================================================
# TAB 1 — ENGAGEMENT VS CHURN OVERVIEW
# =========================================================

with tab1:

    module_header(
        icon="📊",
        label="Customer Behaviour Analysis",
        title="Engagement vs Churn Overview",
    )

    # ... your chart + stats panel code stays exactly the same ...

    engagement_analysis = (
        filtered_df.groupby("EngagementProfile")
        .agg(ChurnRate=("Exited", "mean"), CustomerCount=("Exited", "count"))
        .reset_index()
    )

    engagement_analysis["ChurnRate"] = engagement_analysis["ChurnRate"] * 100

    fig1 = px.bar(
        engagement_analysis,
        x="EngagementProfile",
        y="ChurnRate",
        color="EngagementProfile",
        text="CustomerCount",
        title="Churn Rate by Engagement Profile",
        color_discrete_sequence=px.colors.qualitative.Bold,
    )

    fig1.update_layout(
        plot_bgcolor="white",
        height=460,
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
        margin=dict(t=50, b=20, l=20, r=20),
        xaxis=dict(
            showgrid=False,
            linecolor="#E2E8F0",
            showticklabels=False,
        ),
        yaxis=dict(gridcolor="#F1F5F9", linecolor="#E2E8F0"),
        # height=500,
        width=600,
    )

    fig1.update_traces(textposition="outside", width=0.64, textfont_size=11)

    # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    # st.plotly_chart(fig1, use_container_width=True)
    # st.markdown('</div>', unsafe_allow_html=True)

    best_profile = engagement_analysis.loc[engagement_analysis["ChurnRate"].idxmin()]

    worst_profile = engagement_analysis.loc[engagement_analysis["ChurnRate"].idxmax()]

    # ── 60 / 40 split — Chart left, Stats panel right ──
    col_chart, col_stats = st.columns([7, 3])

    with col_chart:
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig1, use_container_width=True)
        # st.markdown('</div>', unsafe_allow_html=True)

    with col_stats:

        # ── Build segment rows HTML safely (no f-string CSS braces) ──
        rows_html = ""
        for _, row in engagement_analysis.sort_values("ChurnRate").iterrows():
            bar_pct = min(int(row["ChurnRate"]), 100)
            churn_val = round(row["ChurnRate"], 1)
            count_val = f"{int(row['CustomerCount']):,}"
            profile_name = row["EngagementProfile"]

            if row["ChurnRate"] == engagement_analysis["ChurnRate"].min():
                color = "#059669"
            elif row["ChurnRate"] == engagement_analysis["ChurnRate"].max():
                color = "#DC2626"
            else:
                color = "#D97706"

            rows_html += (
                '<div style="margin-bottom:1.1rem;">'
                '<div style="display:flex;justify-content:space-between;'
                'font-size:0.78rem;font-weight:600;color:#334155;margin-bottom:0.3rem;">'
                f"<span>{profile_name}</span>"
                f'<span style="color:{color};">{churn_val}%</span>'
                "</div>"
                '<div style="background:#F1F5F9;border-radius:6px;height:8px;overflow:hidden;">'
                f'<div style="width:{bar_pct}%;background:{color};height:8px;border-radius:6px;"></div>'
                "</div>"
                f'<div style="font-size:0.7rem;color:#94A3B8;margin-top:0.2rem;">{count_val} customers</div>'
                "</div>"
            )

        # ── Key findings block ──
        best_name = best_profile["EngagementProfile"]
        best_churn = f"{best_profile['ChurnRate']:.2f}%"
        worst_name = worst_profile["EngagementProfile"]
        worst_churn = f"{worst_profile['ChurnRate']:.2f}%"

        # ── Wrapper card ──
        panel_html = (
            '<div style="background:#FFFFFF;border-radius:12px;padding:1.4rem 1.6rem;'
            "box-shadow:0 2px 12px rgba(0,0,0,0.06);height:100%;"
            "height:460px;"
            "overflow-y:auto;"
            'display:flex;flex-direction:column;">'
            '<div style="font-size:0.72rem;font-weight:700;color:#003299;'
            "text-transform:uppercase;letter-spacing:0.09em;"
            'margin-bottom:1.2rem;padding-bottom:0.6rem;border-bottom:2px solid #F1F5F9;">'
            "📊 Segment Churn Breakdown"
            "</div>" + rows_html
            # + findings_html
            + "</div>"
        )

        st.markdown(panel_html, unsafe_allow_html=True)


# =========================================================
# TAB 2 — PRODUCT UTILIZATION IMPACT ANALYSIS
# =========================================================

with tab2:

    module_header(
        icon="📦",
        label="Product Adoption Analysis",
        title="Product Utilization Impact Analysis",
    )

    product_analysis = (
        filtered_df.groupby("NumOfProducts")
        .agg(ChurnRate=("Exited", "mean"), CustomerCount=("Exited", "count"))
        .reset_index()
    )

    product_analysis["ChurnRate"] = product_analysis["ChurnRate"] * 100

    fig2 = px.bar(
        product_analysis,
        x="NumOfProducts",
        y="ChurnRate",
        color="NumOfProducts",
        text="CustomerCount",
        title="Churn Rate by Number of Products",
        color_continuous_scale="Blues",
    )

    fig2.update_layout(
        plot_bgcolor="white",
        height=490,
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        margin=dict(t=50, b=20, l=10, r=10),
        xaxis=dict(showgrid=False, linecolor="#E2E8F0"),
        yaxis=dict(gridcolor="#F1F5F9", linecolor="#E2E8F0"),
    )

    fig2.update_traces(textposition="outside", textfont_size=11)

    single_multi = filtered_df.groupby("ProductType")["Exited"].mean().reset_index()

    single_multi["RetentionRate"] = (1 - single_multi["Exited"]) * 100

    # Label Updated Pie chart

    figp = px.pie(
        single_multi,
        names="ProductType",
        values="RetentionRate",
        title="Single vs Multi Product Retention",
        color_discrete_sequence=["#003299", "#FFD700"],
        hole=0.42,
        height=440,
        hover_data={"Exited": ":.2%"},  # shows churn rate on hover too
    )

    figp.update_traces(textinfo="label+percent", textfont_size=12)

    # =========================================================
    # CHART 1 — Churn Rate by Number of Products + Breakdown
    # =========================================================
    st.markdown("### 📋 Churn Rate by Number of Products and Breakdown ")
    col1_chart, col1_panel = st.columns([7, 3])

    with col1_chart:
        # sub_header(
        # icon="📊",
        # title="Churn Rate by Number of Products",
        # tag="Core Metric"
        # )
        #        st.markdown('<div class="chart-card">', unsafe_allow_html=True)

        st.plotly_chart(fig2, use_container_width=True)
    #
    #        st.markdown('</div>', unsafe_allow_html=True)

    with col1_panel:
        best_product = product_analysis.loc[product_analysis["ChurnRate"].idxmin()]
        worst_product = product_analysis.loc[product_analysis["ChurnRate"].idxmax()]

        best_rate = best_product["ChurnRate"]
        worst_rate = worst_product["ChurnRate"]

        gap = worst_rate - best_rate

        # Build a clean label column for display (e.g. "2 Products")
        product_analysis_display = product_analysis.copy()
        product_analysis_display["ProductLabel"] = (
            product_analysis_display["NumOfProducts"].astype(str) + " Product(s)"
        )
        if gap >= 20:
            finding_text = (
                f"📈 Customers with <b>{int(best_product['NumOfProducts'])} product(s)</b> "
                f"have the lowest churn "
                f"(<b>{best_rate:.2f}%</b>), while customers with "
                f"<b>{int(worst_product['NumOfProducts'])} product(s)</b> experience "
                f"the highest churn (<b>{worst_rate:.2f}%</b>). "
                f"This represents a <b>{gap:.2f} percentage-point</b> difference, "
                f"indicating that product depth is a major driver of customer retention."
            )

        elif gap >= 10:
            finding_text = (
                f"📈 Customers with <b>{int(best_product['NumOfProducts'])} product(s)</b> "
                f"show noticeably better retention than customers with "
                f"<b>{int(worst_product['NumOfProducts'])} product(s)</b>. "
                f"The churn gap of <b>{gap:.2f} percentage points</b> suggests that "
                f"increasing product adoption can significantly improve customer loyalty."
            )

        else:
            finding_text = (
                f"📈 Churn differences across product groups are relatively small "
                f"(<b>{gap:.2f} percentage points</b>). "
                f"Additional customer attributes beyond product count may have a stronger "
                f"influence on retention."
            )
        # st.markdown("<div style='height:2.3rem;'></div>", unsafe_allow_html=True)  # aligns with sub_header height

        render_breakdown_panel(
            data_df=product_analysis_display,
            label_col="ProductLabel",
            value_col="ChurnRate",
            count_col="CustomerCount",
            panel_title="Product Count Breakdown",
            best_label=f"{int(best_product['NumOfProducts'])} Product(s)",
            worst_label=f"{int(worst_product['NumOfProducts'])} Product(s)",
            best_val=best_product["ChurnRate"],
            worst_val=worst_product["ChurnRate"],
            panel_height=490,
            finding_text=finding_text,
        )

    # =========================================================
    # SINGLE VS MULTI PRODUCT PIE CHART
    # — Filter-responsive, graceful missing-category handling
    # =========================================================

    # ── Always build from filtered_df (filter-responsive) ──
    single_multi = filtered_df.groupby("ProductType")["Exited"].mean().reset_index()

    single_multi["RetentionRate"] = ((1 - single_multi["Exited"]) * 100).round(2)

    # ── Add customer counts for breakdown panel ──
    single_multi_counts = (
        filtered_df.groupby("ProductType")["Exited"].count().reset_index()
    )
    single_multi_counts.columns = ["ProductType", "CustomerCount"]

    single_multi = single_multi.merge(single_multi_counts, on="ProductType", how="left")

    # ── Detect which categories exist in current filter ──
    has_single = "Single Product" in single_multi["ProductType"].values
    has_multi = "Multi Product" in single_multi["ProductType"].values

    # =========================================================
    # LAYOUT — Chart + Panel
    # =========================================================
    st.markdown("### 📋 Single vs Multi Product Retention + Breakdown")
    col2_charts, col2_panels = st.columns([7, 3])

    with col2_charts:

        # sub_header(
        #  icon="🥧",
        # title="Single vs Multi-Product Retention Split"
        #    )

        # ── CASE 1: Both categories exist — show normal pie chart ──
        if has_single and has_multi:

            figp = px.pie(
                single_multi,
                names="ProductType",
                values="RetentionRate",
                title="Single vs Multi Product Retention",
                color_discrete_sequence=["#003299", "#FFD700"],
                hole=0.42,
                height=440,
                hover_data={"Exited": ":.2%"},
            )

            figp.update_traces(textinfo="label+percent", textfont_size=12)

            # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
            st.plotly_chart(figp, use_container_width=True)
            # st.markdown('</div>', unsafe_allow_html=True)

        # ── CASE 2: Single product missing (filter excludes it) ──
        elif not has_single and has_multi:

            st.markdown(
                """
             <div style="background:#FFFFFF; border-radius:12px;
                    padding:2.5rem 2rem; box-shadow:0 2px 12px rgba(0,0,0,0.06);
                    height:440px; display:flex; flex-direction:column;
                    justify-content:center; align-items:center; text-align:center;
                    box-sizing:border-box;">
             <div style="font-size:2.5rem; margin-bottom:1rem;">🥧</div>
             <div style="font-size:0.95rem; font-weight:700; color:#001A57;
                        margin-bottom:0.6rem;">
                Single vs Multi-Product Chart
             </div>
             <div style="font-size:0.85rem; color:#64748B; line-height:1.7;
                        max-width:280px;">
                This chart compares <strong>Single Product</strong> vs
                <strong>Multi Product</strong> retention.<br><br>
                Your current filter excludes single-product customers
                (Number of Products slider starts at 2 or higher).<br><br>
                <span style="color:#003299; font-weight:600;">
                    Include Product = 1 in your filter to see both slices.
                </span>
             </div>
             </div>
             """,
                unsafe_allow_html=True,
            )

        # ── CASE 3: Multi product missing (only single selected) ──
        elif has_single and not has_multi:

            st.markdown(
                """
             <div style="background:#FFFFFF; border-radius:12px;
                    padding:2.5rem 2rem; box-shadow:0 2px 12px rgba(0,0,0,0.06);
                    height:440px; display:flex; flex-direction:column;
                    justify-content:center; align-items:center; text-align:center;
                    box-sizing:border-box;">
             <div style="font-size:2.5rem; margin-bottom:1rem;">🥧</div>
             <div style="font-size:0.95rem; font-weight:700; color:#001A57;
                        margin-bottom:0.6rem;">
                Single vs Multi-Product Chart
             </div>
             <div style="font-size:0.85rem; color:#64748B; line-height:1.7;
                        max-width:280px;">
                This chart compares <strong>Single Product</strong> vs
                <strong>Multi Product</strong> retention.<br><br>
                Your current filter only includes single-product customers.<br><br>
                <span style="color:#003299; font-weight:600;">
                    Include Products 2+ in your filter to see the comparison.
                </span>
             </div>
            </div>
            """,
                unsafe_allow_html=True,
            )

        # ── CASE 4: Neither exists (extreme filter) ──
        else:

            st.markdown(
                """
            <div style="background:#FFFBEB; border:1px solid #FCD34D;
                    border-radius:12px; padding:1.5rem; height:440px;
                    display:flex; align-items:center; justify-content:center;
                    text-align:center; box-sizing:border-box;">
             <div style="font-size:0.88rem; color:#78350F; font-weight:500;">
                ⚠ No product data available for the current filter selection.
                Please adjust your filters.
             </div>
             </div>
             """,
                unsafe_allow_html=True,
            )

    # =========================================================
    # BREAKDOWN PANEL
    # =========================================================

    with col2_panels:
        if has_single and has_multi:

            single_multi_display = single_multi.copy()
            single_multi_display["ChurnRatePct"] = (
                single_multi_display["Exited"] * 100
            ).round(2)

            best_pt = single_multi_display.loc[
                single_multi_display["ChurnRatePct"].idxmin()
            ]
            worst_pt = single_multi_display.loc[
                single_multi_display["ChurnRatePct"].idxmax()
            ]

            # ── Dynamic finding text ──
            single_churn_pie = safe_get_value(
                single_multi_display, "ProductType", "Single Product", "ChurnRatePct"
            )
            multi_churn_pie = safe_get_value(
                single_multi_display, "ProductType", "Multi Product", "ChurnRatePct"
            )

            if single_churn_pie is not None and multi_churn_pie is not None:
                pie_gap = round(single_churn_pie - multi_churn_pie, 2)

                if pie_gap >= 20:
                    loyalty_word = "dramatically"
                elif pie_gap >= 10:
                    loyalty_word = "significantly"
                else:
                    loyalty_word = "moderately"

                pie_finding = (
                    f"📈 Multi-product customers churn at "
                    f"<strong>{multi_churn_pie:.1f}%</strong> vs "
                    f"<strong>{single_churn_pie:.1f}%</strong> "
                    f"for single-product — {loyalty_word} more loyal "
                    f"by <strong>{pie_gap:.1f} pts</strong>."
                )
            else:
                pie_finding = "📈 Multi-product customers show stronger retention."

            render_breakdown_panel(
                data_df=single_multi_display,
                label_col="ProductType",
                value_col="ChurnRatePct",
                count_col="CustomerCount",
                panel_title="Product Type Breakdown",
                best_label=best_pt["ProductType"],
                worst_label=worst_pt["ProductType"],
                best_val=best_pt["ChurnRatePct"],
                worst_val=worst_pt["ChurnRatePct"],
                panel_height=440,
                finding_text=pie_finding,
            )

        else:

            # ── Panel placeholder when chart can't render ──
            st.markdown(
                """
            <div style="background:#FFFFFF; border-radius:12px;
                    padding:1.4rem 1.6rem; height:440px;
                    box-shadow:0 2px 12px rgba(0,0,0,0.06);
                    display:flex; align-items:center; justify-content:center;
                    text-align:center; box-sizing:border-box;">
             <div style="font-size:0.85rem; color:#94A3B8; line-height:1.7;">
                📊 Breakdown panel will appear<br>
                when both product types are<br>
                present in the filter selection.
             </div>
             </div>
            """,
                unsafe_allow_html=True,
            )

    fig4 = px.line(
        product_analysis,
        x="NumOfProducts",
        y="ChurnRate",
        markers=True,
        title="Product Depth vs Churn Relationship",
    )

    fig4.update_layout(
        plot_bgcolor="white",
        height=460,
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        margin=dict(t=50, b=20, l=10, r=10),
        xaxis=dict(showgrid=False, linecolor="#E2E8F0"),
        yaxis=dict(gridcolor="#F1F5F9", linecolor="#E2E8F0"),
    )
    fig4.update_traces(
        line=dict(color="#003299", width=3),
        marker=dict(size=10, color="#FFD700", line=dict(color="#003299", width=2)),
    )

    best_product = product_analysis.loc[product_analysis["ChurnRate"].idxmin()]

    worst_product = product_analysis.loc[product_analysis["ChurnRate"].idxmax()]

    # =========================================================
    # CHART 3 — Product Depth vs Churn Relationship + Breakdown
    # =========================================================
    st.markdown("### 📋 Product Depth vs Churn Relationship + Breakdown")
    col3_chart, col3_panel = st.columns([7, 3])

    with col3_chart:
        # sub_header(
        # icon="📈",
        # title="Product Depth vs Churn Relationship"
        # )
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig4, use_container_width=True)
        # st.markdown('</div>', unsafe_allow_html=True)

    with col3_panel:
        best_depth = product_analysis.loc[product_analysis["ChurnRate"].idxmin()]
        worst_depth = product_analysis.loc[product_analysis["ChurnRate"].idxmax()]

        # st.markdown("<div style='height:2.3rem;'></div>", unsafe_allow_html=True)
        gap = worst_depth["ChurnRate"] - best_depth["ChurnRate"]

        if gap >= 20:
            finding_text1 = (
                f"🚨 Product depth is a critical retention driver. Customers with "
                f"{int(best_depth['NumOfProducts'])} products have the lowest churn "
                f"({best_depth['ChurnRate']:.1f}%), while customers with "
                f"{int(worst_depth['NumOfProducts'])} product(s) have the highest churn "
                f"({worst_depth['ChurnRate']:.1f}%). The {gap:.1f}-point gap indicates a significant opportunity for cross-selling."
            )

        elif gap >= 10:
            finding_text1 = (
                f"📈 Increasing product adoption is associated with improved retention. "
                f"The churn difference between the highest- and lowest-risk groups is {gap:.1f} percentage points."
            )

        else:
            finding_text1 = f"📌 Product depth shows a modest relationship with churn, with a difference of {gap:.1f} percentage points across customer groups."

        render_breakdown_panel(
            data_df=product_analysis_display,  # reuse the labeled version from Chart 1
            label_col="ProductLabel",
            value_col="ChurnRate",
            count_col="CustomerCount",
            panel_title="Depth Trend Breakdown",
            best_label=f"{int(best_depth['NumOfProducts'])} Product(s)",
            worst_label=f"{int(worst_depth['NumOfProducts'])} Product(s)",
            best_val=best_depth["ChurnRate"],
            worst_val=worst_depth["ChurnRate"],
            finding_text=finding_text1,
        )

    # Finding box

    # ── Quantify the single-vs-multi product lift ──

    single = single_multi.loc[single_multi["ProductType"] == "Single Product", "Exited"]

    multi = single_multi.loc[single_multi["ProductType"] == "Multi Product", "Exited"]

    single_churn = round(single.iloc[0] * 100, 2) if not single.empty else None
    multi_churn = round(multi.iloc[0] * 100, 2) if not multi.empty else None

    if single_churn is not None and multi_churn is not None:
        product_lift = round(single_churn - multi_churn, 2)
    else:
        product_lift = None
    # Fix for error in single selection in single churn,multichurn,product lift

    if product_lift is not None:

        comparison_text = f"""
       📊 <strong>Single vs Multi-Product Gap</strong><br>

       • Single-product customers churn at
       <strong>{single_churn:.2f}%</strong>

       • Multi-product customers churn at
       <strong>{multi_churn:.2f}%</strong><br>

       • Retention Lift:
       <strong>{product_lift:.2f} percentage points</strong>
       """

    else:

        comparison_text = """
       📊 <strong>Single vs Multi-Product Gap</strong><br>

       ⚠ Comparison unavailable.<br>

       The current filter contains only
       <strong>multi-product customers</strong>.<br>

       Please include <strong>1 Product</strong> in the filter
       to compare single-product and multi-product churn.
       """

    st.markdown(
        f"""
    <div class="finding-box">
    <div class="finding-title">📋 Product Utilization Findings</div>
    {comparison_text} </div>
    """,
        unsafe_allow_html=True,
    )

    # watch this thershhold callout
    # Calculate the specific jump from 1 to 2 products
    # churn_1 = product_analysis.loc[product_analysis['NumOfProducts'] == 1, 'ChurnRate'].values
    # churn_2 = product_analysis.loc[product_analysis['NumOfProducts'] == 2, 'ChurnRate'].values

    churn_1_full = df.loc[df["NumOfProducts"] == 1, "Exited"].mean() * 100
    churn_2_full = df.loc[df["NumOfProducts"] == 2, "Exited"].mean() * 100
    threshold_jump = round(churn_1_full - churn_2_full, 2)

    # if len(churn_1_full) > 0 and len(churn_2_full) > 0:
    #  threshold_jump = round(churn_1_full[0] - churn_2_full[0], 2)

    st.markdown(
        f"""
    <div style="background:#EFF4FF; border:1px solid #C7D9FF; border-radius:10px;
                padding:0.9rem 1.3rem; margin-top:0.8rem; font-size:0.85rem; color:#001A57;">
        🎯 <strong>Critical Threshold:</strong> Moving a customer from
        1 to 2 products reduces churn by
        <strong>{threshold_jump:.2f} percentage points</strong> —
        the single most impactful product-adoption milestone.
    </div>
    """,
        unsafe_allow_html=True,
    )

# =========================================================
# TAB 3 — HIGH-VALUE DISENGAGED CUSTOMER DETECTOR
# =========================================================

with tab3:

    module_header(
        icon="💰",
        label="Module 3 · Premium Customer Risk Analysis",
        title="High-Value Disengaged Customer Detector",
    )

    # Balance vs Activity Cross Analysis

    figbalact = px.box(
        filtered_df,
        x="IsActiveMember",
        y="Balance",
        color="IsActiveMember",
        title="Balance vs Activity",
    )

    # st.plotly_chart(
    #    figbalact,-
    #    use_container_width=True
    # )
    # cross tab of activity vs churn analysis

    st.subheader("📊 Balance Vs Activity Cross Analysis")

    cross_tab_pct = (
        pd.crosstab(
            filtered_df["IsActiveMember"], filtered_df["Exited"], normalize="index"
        )
        * 100
    )

    # st.dataframe(cross_tab_pct.round(2))

    # balance activity and cross tab in two columns

    # =========================================================
    # BALANCE VS ACTIVITY CROSS ANALYSIS
    # =========================================================

    # ── Create readable labels (don't touch original column) ──
    filtered_df["ActivityLabel"] = filtered_df["IsActiveMember"].map(
        {0: "Inactive", 1: "Active"}
    )

    # ── Box Plot — Balance Distribution by Activity ──
    chart_title("Balance Distribution: Active vs Inactive Customers")

    figbalact = px.box(
        filtered_df,
        x="ActivityLabel",
        y="Balance",
        color="ActivityLabel",
        title="Balance Distribution by Activity Status",
        color_discrete_map={"Active": "#003299", "Inactive": "#DC2626"},
    )

    figbalact.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        xaxis_title="Activity Status",
        yaxis_title="Balance (€)",
        xaxis=dict(showgrid=False, linecolor="#E2E8F0"),
        yaxis=dict(gridcolor="#F1F5F9", linecolor="#E2E8F0"),
        showlegend=False,
    )

    # ── Cross-tab — Activity vs Churn ──
    cross_tab_pct = (
        pd.crosstab(
            filtered_df["ActivityLabel"], filtered_df["Exited"], normalize="index"
        )
        * 100
    )

    # Ensure both columns exist
    cross_tab_pct = cross_tab_pct.reindex(columns=[0, 1], fill_value=0)

    # Rename columns
    cross_tab_pct.columns = ["Retained (%)", "Churned (%)"]

    cross_tab_pct = cross_tab_pct.round(2)
    cross_tab_pct.columns = ["Retained (%)", "Churned (%)"]
    cross_tab_pct.index.name = "Activity Status"

    # ── Two-column layout ──
    colbalact, colcross = st.columns([6, 4])

    with colbalact:
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(figbalact, use_container_width=True)
        # st.markdown('</div>', unsafe_allow_html=True)

    with colcross:
        st.markdown(
            """
         <div style="background:#FFFFFF; border-radius:12px; padding:1.4rem 1.6rem;
                box-shadow:0 2px 12px rgba(0,0,0,0.06); height:100%;">
         <div style="font-size:0.72rem; font-weight:700; color:#003299;
                    text-transform:uppercase; letter-spacing:0.09em;
                    margin-bottom:1rem; padding-bottom:0.6rem;
                    border-bottom:2px solid #F1F5F9;">
            📊 Activity vs Churn Crosstab
         </div>
         """,
            unsafe_allow_html=True,
        )

        st.dataframe(
            cross_tab_pct,
            use_container_width=True,
            column_config={
                "Retained (%)": st.column_config.NumberColumn(format="%.2f%%"),
                "Churned (%)": st.column_config.NumberColumn(format="%.2f%%"),
            },
        )

        st.markdown("</div>", unsafe_allow_html=True)

    # =========================================================
    # FINDINGS — BUSINESS INTERPRETATION
    # =========================================================

    # =========================================================
    # SAFE CROSSTAB LOOKUP — Balance vs Activity Cross Analysis
    # =========================================================

    # ── Rename columns safely first ──
    cross_tab_pct.columns = ["Retained (%)", "Churned (%)"]
    cross_tab_pct.index.name = "Activity Status"

    # ── Safe lookup — never assume Active/Inactive exists ──
    def safe_crosstab_value(crosstab_df, row_label, col_label):
        """
        Safely retrieves a value from a crosstab.
        Returns None if the row or column doesn't exist
        (happens when filters remove an entire activity category).
        """
        if row_label in crosstab_df.index and col_label in crosstab_df.columns:
            return round(crosstab_df.loc[row_label, col_label], 2)
        return None

    churn_active = safe_crosstab_value(cross_tab_pct, "Active", "Churned (%)")
    churn_inactive = safe_crosstab_value(cross_tab_pct, "Inactive", "Churned (%)")

    # =========================================================
    # BUILD FINDING TEXT SAFELY
    # =========================================================

    median_active = (
        filtered_df[filtered_df["ActivityLabel"] == "Active"]["Balance"].median()
        if "Active" in filtered_df["ActivityLabel"].values
        else None
    )

    median_inactive = (
        filtered_df[filtered_df["ActivityLabel"] == "Inactive"]["Balance"].median()
        if "Inactive" in filtered_df["ActivityLabel"].values
        else None
    )

    # ── Case 1: Both Active and Inactive present ──
    if churn_active is not None and churn_inactive is not None:

        churn_gap = round(churn_inactive - churn_active, 2)

        # ── Gap severity ──
        if churn_gap >= 20:
            gap_word = "dramatically"
            gap_insight = (
                "Activity status is a dominant churn predictor — "
                "re-engagement campaigns have very high ROI justification."
            )
        elif churn_gap >= 10:
            gap_word = "significantly"
            gap_insight = (
                "Activity status is a reliable churn indicator — "
                "re-engagement programs are clearly justified."
            )
        else:
            gap_word = "moderately"
            gap_insight = (
                "Activity status shows a measurable but limited "
                "churn impact under the current filter selection."
            )

        # ── Balance comparison ──
        if median_active is not None and median_inactive is not None:
            balance_diff_pct = (
                round(((median_inactive - median_active) / median_active) * 100, 1)
                if median_active != 0
                else 0
            )

            direction = "more" if balance_diff_pct > 0 else "less"

            balance_sentence = (
                f"Median balance — Active: "
                f"<strong>€{median_active:,.0f}</strong> | "
                f"Inactive: <strong>€{median_inactive:,.0f}</strong> — "
                f"inactive customers hold "
                f"<strong>{abs(balance_diff_pct):.1f}% {direction}</strong> "
                f"balance than active customers, confirming that "
                f"<strong>balance alone does not indicate engagement.</strong>"
            )
        else:
            balance_sentence = (
                "Balance comparison unavailable under " "current filter selection."
            )

        # ── Pre-format all values ──
        churn_active_str = f"{churn_active:.2f}"
        churn_inactive_str = f"{churn_inactive:.2f}"
        churn_gap_str = f"{churn_gap:.2f}"

        # ── Build finding box HTML ──
        finding_html = (
            '<div class="finding-box">'
            '<div class="finding-title">'
            "📋 Balance vs Activity Findings"
            "</div>"
            f"💰 {balance_sentence}<br><br>"
            f"⚠ <strong>Churn Gap:</strong> Inactive customers churn at "
            f"<strong>{churn_inactive_str}%</strong> vs Active customers at "
            f"<strong>{churn_active_str}%</strong> — "
            f"<strong>{gap_word}</strong> higher by "
            f"<strong>{churn_gap_str} percentage points</strong>.<br><br>"
            f"📌 <strong>Key Insight:</strong> {gap_insight}<br>"
            f"💡 <strong>Conclusion:</strong> Activity status is a far "
            f"stronger churn predictor than balance size. A high-balance "
            f"inactive customer is still high-risk — "
            f"<strong>balance does not buy loyalty, engagement does.</strong>"
            "</div>"
        )

    # ── Case 2: Only Active customers in filter ──
    elif churn_active is not None and churn_inactive is None:

        finding_html = (
            '<div class="finding-box">'
            '<div class="finding-title">📋 Balance vs Activity Findings</div>'
            "⚠ <strong>Comparison Unavailable:</strong> "
            "The current filter selection contains only "
            "<strong>Active</strong> customers — "
            "no Inactive customers are present to compare against.<br><br>"
            f"📊 Active customer churn rate: "
            f"<strong>{churn_active:.2f}%</strong>.<br><br>"
            "💡 Include Inactive engagement profiles in your "
            "filter to enable the full Active vs Inactive comparison."
            "</div>"
        )

    # ── Case 3: Only Inactive customers in filter ──
    elif churn_inactive is not None and churn_active is None:

        finding_html = (
            '<div class="finding-box">'
            '<div class="finding-title">📋 Balance vs Activity Findings</div>'
            "⚠ <strong>Comparison Unavailable:</strong> "
            "The current filter selection contains only "
            "<strong>Inactive</strong> customers — "
            "no Active customers are present to compare against.<br><br>"
            f"📊 Inactive customer churn rate: "
            f"<strong>{churn_inactive:.2f}%</strong>.<br><br>"
            "💡 Include Active engagement profiles in your "
            "filter to enable the full Active vs Inactive comparison."
            "</div>"
        )

    # ── Case 4: Neither present (extreme filter) ──
    else:

        finding_html = (
            '<div class="finding-box">'
            '<div class="finding-title">📋 Balance vs Activity Findings</div>'
            "⚠ <strong>No Data Available:</strong> "
            "The current filter selection has removed all customers. "
            "Please adjust your sidebar filters."
            "</div>"
        )

    st.markdown(finding_html, unsafe_allow_html=True)

    # median_active = filtered_df[filtered_df["ActivityLabel"] == "Active"][
    #   "Balance"
    # ].median()
    # median_inactive = filtered_df[filtered_df["ActivityLabel"] == "Inactive"][
    #   "Balance"
    # ].median()

    # churn_active = cross_tab_pct.loc["Active", "Churned (%)"]
    # churn_inactive = cross_tab_pct.loc["Inactive", "Churned (%)"]

    # churn_gap = round(churn_inactive - churn_active, 2)

    # balance_diff_pct = (
    #   round(((median_inactive - median_active) / median_active) * 100, 2)
    #  if median_active != 0
    # else 0
    # )

    # Salary–balance mismatch detection

    st.markdown("### 📋 Salary balance mismatch detection")

    # st.markdown("""
    # <div class="section-header">
    # <span class="icon">💰</span>
    # <span class="title">Salary–balance mismatch detection</span>
    # </div>
    # """, unsafe_allow_html=True)

    fig5 = px.scatter(
        filtered_df,
        x="EstimatedSalary",
        y="Balance",
        color="Exited",
        hover_data=["CustomerId", "NumOfProducts"],
        title="Salary vs Balance Analysis",
        color_discrete_map={0: "#003299", 1: "#DC2626"},
    )

    fig5.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        margin=dict(t=50, b=20, l=10, r=10),
        xaxis=dict(gridcolor="#F1F5F9", linecolor="#E2E8F0"),
        yaxis=dict(gridcolor="#F1F5F9", linecolor="#E2E8F0"),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )

    # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    # st.plotly_chart(fig5, use_container_width=True)
    # st.markdown('</div>', unsafe_allow_html=True)

    # A simple, explainable benchmark: average Balance-to-Salary ratio across all customers
    avg_ratio = filtered_df["Balance"].sum() / filtered_df["EstimatedSalary"].sum()

    filtered_df["ExpectedBalance"] = filtered_df["EstimatedSalary"] * avg_ratio

    # calculate the mismatch score

    filtered_df["BalanceMismatch"] = (
        filtered_df["Balance"] - filtered_df["ExpectedBalance"]
    )

    filtered_df["MismatchPercent"] = (
        (filtered_df["BalanceMismatch"] / filtered_df["ExpectedBalance"]) * 100
    ).round(2)

    # classify into mismatch category

    def mismatch_category(row):
        if row["MismatchPercent"] >= 50:
            return "Over-Performing (High Balance)"
        elif row["MismatchPercent"] <= -50:
            return "Under-Performing (Low Balance Risk)"
        else:
            return "Balanced / Expected Range"

    filtered_df["MismatchCategory"] = filtered_df.apply(mismatch_category, axis=1)

    # Add the bench mark line to scatter plot

    # =========================================================
    # SALARY VS BALANCE SCATTER — MISMATCH DETECTION (POLISHED)
    # =========================================================

    # ── Force categorical treatment so legend shows cleanly (not a color bar) ──
    filtered_df["ChurnStatus"] = filtered_df["Exited"].map(
        {0: "Retained", 1: "Churned"}
    )

    fig5 = px.scatter(
        filtered_df,
        x="EstimatedSalary",
        y="Balance",
        color="ChurnStatus",  # ← categorical string column, not numeric
        hover_data=["CustomerId", "NumOfProducts", "MismatchCategory"],
        title="Salary vs Balance Analysis — Mismatch Detection",
        color_discrete_map={"Retained": "#003299", "Churned": "#DC2626"},
        category_orders={"ChurnStatus": ["Retained", "Churned"]},
        opacity=0.65,  # ← softer dots, benchmark line stands out more
    )

    # ── Slightly smaller, cleaner markers ──
    fig5.update_traces(
        marker=dict(size=6, line=dict(width=0)), selector=dict(mode="markers")
    )

    # ── Add the expected-balance benchmark line ──
    sorted_df = filtered_df.sort_values("EstimatedSalary")

    fig5.add_scatter(
        x=sorted_df["EstimatedSalary"],
        y=sorted_df["ExpectedBalance"],
        mode="lines",
        name="Expected Balance (Benchmark)",
        line=dict(color="#D4A017", width=2.5, dash="dash"),  # ← deeper gold, less neon
    )

    # ── Layout — fixed height + legend moved to top (horizontal, compact) ──
    fig5.update_layout(
        height=460,  # ← matches your panel height standard
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        xaxis=dict(
            title="Estimated Salary (€)",
            gridcolor="#F1F5F9",
            linecolor="#E2E8F0",
            tickformat=",.0f",
        ),
        yaxis=dict(
            title="Balance (€)",
            gridcolor="#F1F5F9",
            linecolor="#E2E8F0",
            tickformat=",.0f",
        ),
        margin=dict(t=70, b=20, l=10, r=10),
        # ── Legend: horizontal strip ABOVE the plot, not a vertical bar on the side ──
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=11),
            title=None,
        ),
    )

    # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    # st.plotly_chart(fig5, use_container_width=True)
    # st.markdown('</div>', unsafe_allow_html=True)
    # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    # st.plotly_chart(fig5, use_container_width=True)
    # st.markdown('</div>', unsafe_allow_html=True)

    # =========================================================
    # CHART — Salary vs Balance Scatter + Mismatch Breakdown
    # =========================================================
    chart_title("Salary-Balance Mismatch Analysis and Breakdown")
    col_scatter, col_scatter_panel = st.columns([7, 3])

    with col_scatter:
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig5, use_container_width=True)
        # st.markdown('</div>', unsafe_allow_html=True)

    with col_scatter_panel:

        # ── Category counts + churn rate per category ──
        mismatch_quick = (
            filtered_df.groupby("MismatchCategory")
            .agg(ChurnRate=("Exited", "mean"), CustomerCount=("Exited", "count"))
            .reset_index()
        )

        mismatch_quick["ChurnRate"] = (mismatch_quick["ChurnRate"] * 100).round(2)
        total_customers_mismatch = mismatch_quick["CustomerCount"].sum()

        # total_customers = mismatch_quick["CustomerCount"].sum()

        mismatch_quick["CustomerShare"] = (
            mismatch_quick["CustomerCount"] / total_customers_mismatch * 100
        ).round(1)

        highest_risk = mismatch_quick.loc[mismatch_quick["ChurnRate"].idxmax()]

        lowest_risk = mismatch_quick.loc[mismatch_quick["ChurnRate"].idxmin()]

        churn_gap = round(highest_risk["ChurnRate"] - lowest_risk["ChurnRate"], 2)

        if highest_risk["ChurnRate"] >= 30:

            recommendation = (
                "Immediate retention campaigns should target this segment. "
                "Customers in this category represent the highest probability of churn."
            )

        elif highest_risk["ChurnRate"] >= 20:

            recommendation = (
                "Retention initiatives should prioritize this segment "
                "before customer attrition increases."
            )

        else:

            recommendation = "Continue monitoring this segment while maintaining current engagement strategies."

        # ── Most extreme under-performing customer (biggest risk) ──
        most_extreme = filtered_df.loc[filtered_df["MismatchPercent"].idxmin()]

        # ── Build category rows ──
        rows_html = ""
        color_map = {
            "Over-Performing (High Balance)": "#059669",
            "Balanced / Expected Range": "#D97706",
            "Under-Performing (Low Balance Risk)": "#DC2626",
        }

        # ── Build category rows (rows_html) — INSIDE loop correctly ──
        rows_html = ""
        color_map = {
            "Over-Performing (High Balance)": "#059669",
            "Balanced / Expected Range": "#D97706",
            "Under-Performing (Low Balance Risk)": "#DC2626",
        }

        for _, row in mismatch_quick.iterrows():
            category = row["MismatchCategory"]
            churn_val = row["ChurnRate"]
            count_val = int(row["CustomerCount"])
            share_pct = round((count_val / total_customers_mismatch) * 100, 1)
            color = color_map.get(category, "#64748B")

            # ── INDENTED CORRECTLY INSIDE THE LOOP ──
            rows_html += (
                '<div style="margin-bottom:1.1rem;">'
                '<div style="display:flex;justify-content:space-between;'
                'font-size:0.76rem;font-weight:600;color:#334155;margin-bottom:0.3rem;">'
                f"<span>{category}</span>"
                f'<span style="color:{color};">{share_pct}%</span>'
                "</div>"
                '<div style="background:#F1F5F9;border-radius:6px;height:8px;overflow:hidden;">'
                f'<div style="width:{share_pct}%;background:{color};'
                f'height:8px;border-radius:6px;"></div>'
                "</div>"
                f'<div style="font-size:0.7rem;color:#94A3B8;margin-top:0.2rem;">'
                f"{count_val:,} customers &nbsp;·&nbsp; {churn_val:.1f}% churn</div>"
                "</div>"
            )

        # ── Build insight block using STRING CONCATENATION (not f-string) ──
        # ── to avoid CSS curly brace conflicts ──
        highest_cat = highest_risk["MismatchCategory"]
        highest_churn = f"{highest_risk['ChurnRate']:.2f}%"
        highest_count = f"{int(highest_risk['CustomerCount']):,}"
        highest_share = f"{highest_risk['CustomerShare']:.1f}%"
        lowest_cat = lowest_risk["MismatchCategory"]
        lowest_churn = f"{lowest_risk['ChurnRate']:.2f}%"
        churn_gap_str = f"{churn_gap:.2f}"

        insight_html = (
            '<div style="margin-top:1.4rem;padding-top:1rem;border-top:1px solid #F1F5F9;">'
            '<div style="font-size:0.72rem;font-weight:700;color:#003299;'
            'text-transform:uppercase;letter-spacing:0.08em;margin-bottom:0.7rem;">'
            "📋 Executive Insights"
            "</div>"
            '<div style="font-size:0.82rem;line-height:1.8;color:#334155;">'
            "🔴 <strong>Highest Risk Segment:</strong><br>"
            f"{highest_cat} (<strong>{highest_churn}</strong> churn)<br><br>"
            "👥 <strong>Customer Base:</strong> "
            f"{highest_count} customers ({highest_share} of portfolio)<br><br>"
            "🟢 <strong>Lowest Risk Segment:</strong><br>"
            f"{lowest_cat} (<strong>{lowest_churn}</strong> churn)<br><br>"
            f"📊 <strong>Risk Gap:</strong> {churn_gap_str} percentage points<br><br>"
            f"💡 <strong>Recommendation:</strong> {recommendation}"
            "</div>"
            "</div>"
        )

        # ── Most extreme customer block ──
        extreme_name = most_extreme["Surname"]
        extreme_id = int(most_extreme["CustomerId"])
        extreme_salary = f"{most_extreme['EstimatedSalary']:,.0f}"
        extreme_balance = f"{most_extreme['Balance']:,.0f}"
        extreme_expected = f"{most_extreme['ExpectedBalance']:,.0f}"
        extreme_mismatch = f"{most_extreme['MismatchPercent']:.1f}"

        extreme_html = (
            '<div style="margin-top:1.2rem;padding-top:0.9rem;border-top:1px solid #F1F5F9;">'
            '<div style="font-size:0.72rem;font-weight:700;color:#003299;'
            'text-transform:uppercase;letter-spacing:0.08em;margin-bottom:0.6rem;">'
            "🎯 Most Extreme Mismatch"
            "</div>"
            '<div style="font-size:0.82rem;color:#334155;line-height:1.7;">'
            f"Customer <strong>#{extreme_id}</strong> ({extreme_name})<br>"
            f"Salary: <strong>€{extreme_salary}</strong> &nbsp;|&nbsp; "
            f"Balance: <strong>€{extreme_balance}</strong><br>"
            f"Expected: <strong>€{extreme_expected}</strong><br>"
            f'<span style="color:#DC2626;font-weight:700;">'
            f"{extreme_mismatch}% below expected</span>"
            "</div>"
            "</div>"
        )

        # ── Wrapper panel — pure string concatenation, zero f-string at outer level ──
        panel_html = (
            '<div style="background:#FFFFFF;border-radius:12px;padding:1.4rem 1.6rem;'
            "box-shadow:0 2px 12px rgba(0,0,0,0.06);"
            'height:460px;overflow-y:auto;box-sizing:border-box;">'
            '<div style="font-size:0.72rem;font-weight:700;color:#003299;'
            "text-transform:uppercase;letter-spacing:0.09em;"
            'margin-bottom:1.2rem;padding-bottom:0.6rem;border-bottom:2px solid #F1F5F9;">'
            "📊 Mismatch Category Share"
            "</div>" + rows_html + insight_html + extreme_html + "</div>"
        )

        st.markdown(panel_html, unsafe_allow_html=True)

    # Mismatch cateory Bar chart
    # st.markdown("### 📋 Salary Balance Mismatch Distribution and Breakdown")
    # chart_title("Customer Distribution by Mismatch Category")

    mismatch_summary = (
        filtered_df.groupby("MismatchCategory")
        .agg(ChurnRate=("Exited", "mean"), CustomerCount=("Exited", "count"))
        .reset_index()
    )

    mismatch_summary["ChurnRate"] = (mismatch_summary["ChurnRate"] * 100).round(2)

    # =========================================================
    # SALARY-BALANCE MISMATCH DISTRIBUTION — FIXED & LABELED
    # =========================================================

    # ── Add line breaks to long category names ──
    mismatch_summary_display = mismatch_summary.copy()

    mismatch_summary_display["MismatchCategory"] = mismatch_summary_display[
        "MismatchCategory"
    ].replace(
        {
            "Over-Performing (High Balance)": "Over-Performing<br>(High Balance)",
            "Balanced / Expected Range": "Balanced /<br>Expected Range",
            "Under-Performing (Low Balance Risk)": "Under-Performing<br>(Low Balance Risk)",
        }
    )

    fig_mismatch = px.bar(
        mismatch_summary_display,
        x="MismatchCategory",
        y="CustomerCount",
        color="ChurnRate",
        text="CustomerCount",
        title="Salary-Balance Mismatch Distribution",
        color_continuous_scale="RdYlGn_r",
        labels={
            "ChurnRate": "Churn Rate (%)",  # ← explicit color bar label
            "CustomerCount": "Customer Count",
            "MismatchCategory": "Mismatch Category",
        },
    )

    fig_mismatch.update_xaxes(tickangle=0)

    fig_mismatch.update_layout(
        height=460,  # ← matches your panel height standard
        plot_bgcolor="white",
        paper_bgcolor="white",
        bargap=0.45,
        font=dict(family="Inter", size=11, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        margin=dict(t=60, b=60, l=10, r=10),  # ← extra bottom margin for 2-line labels
        xaxis=dict(
            showgrid=False,
            linecolor="#E2E8F0",
            title=None,  # category names are self-explanatory
        ),
        yaxis=dict(gridcolor="#F1F5F9", linecolor="#E2E8F0", title="Customer Count"),
        coloraxis_colorbar=dict(
            title=dict(text="Churn<br>Rate (%)", font=dict(size=11)),
            ticksuffix="%",
            len=0.7,
        ),
    )

    fig_mismatch.update_traces(
        textposition="outside", width=0.20, texttemplate="%{text:,}"
    )

    # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    # st.plotly_chart(fig_mismatch, use_container_width=True)
    # st.markdown('</div>', unsafe_allow_html=True)
    # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    # st.plotly_chart(fig_mismatch, use_container_width=True)
    # st.markdown('</div>', unsafe_allow_html=True)

    # =========================================================
    # CHART — Mismatch Distribution Bar Chart + Breakdown
    # =========================================================
    chart_title("Salary-Balance Mismatch Distribution and Breakdown")
    col_bar, col_bar_panel = st.columns([7, 3])

    with col_bar:
        # chart_title("Customer Distribution by Mismatch Category")
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)

        st.plotly_chart(fig_mismatch, use_container_width=True)

        # st.markdown('</div>', unsafe_allow_html=True)

    with col_bar_panel:

        best_cat = mismatch_summary.loc[mismatch_summary["ChurnRate"].idxmin()]
        worst_cat = mismatch_summary.loc[mismatch_summary["ChurnRate"].idxmax()]

        # ── Dynamic finding calculation ──
        churn_gap_bar = round(worst_cat["ChurnRate"] - best_cat["ChurnRate"], 2)

        worst_count = int(worst_cat["CustomerCount"])
        worst_share = round(
            (worst_count / mismatch_summary["CustomerCount"].sum()) * 100, 1
        )

        # ── Gap severity ──
        if churn_gap_bar >= 20:
            gap_word = "dramatically"
            urgency = "🔴 Immediate retention action required"
        elif churn_gap_bar >= 10:
            gap_word = "significantly"
            urgency = "🟡 Priority retention monitoring recommended"
        else:
            gap_word = "moderately"
            urgency = "🟢 Continue standard engagement monitoring"

        # ── Worst category label (cleaned — no HTML line breaks) ──
        worst_label_clean = worst_cat["MismatchCategory"].replace("<br>", " ")
        best_label_clean = best_cat["MismatchCategory"].replace("<br>", " ")

        # ── Build dynamic finding text ──
        bar_finding_text = (
            f"📌 <strong>{worst_label_clean}</strong> customers churn at "
            f"<strong>{worst_cat['ChurnRate']:.1f}%</strong> — "
            f"{gap_word} higher than <strong>{best_label_clean}</strong> "
            f"({best_cat['ChurnRate']:.1f}%), a gap of "
            f"<strong>{churn_gap_bar:.1f} pts</strong>. "
            f"This segment represents <strong>{worst_share:.1f}%</strong> "
            f"of the current customer base ({worst_count:,} customers). "
            f"{urgency}."
        )

        render_breakdown_panel(
            data_df=mismatch_summary,
            label_col="MismatchCategory",
            value_col="ChurnRate",
            count_col="CustomerCount",
            panel_title="Churn Rate by Mismatch Category",
            best_label=best_label_clean,
            worst_label=worst_label_clean,
            best_val=best_cat["ChurnRate"],
            worst_val=worst_cat["ChurnRate"],
            panel_height=460,
            finding_text=bar_finding_text,  # ← fully dynamic now
        )

    # =========================================================
    # FULL UNDERPERFORMING CUSTOMER LIST — PAGINATED + DOWNLOADABLE
    # =========================================================

    chart_title("Underperforming Customers — Wallet-Share Risk Register")

    # ── Full filtered list (not just top 10) ──
    underperforming_full = (
        filtered_df[
            filtered_df["MismatchCategory"] == "Under-Performing (Low Balance Risk)"
        ]
        .sort_values("MismatchPercent")
        .reset_index(drop=True)
    )

    # ── Select & rename columns for clean display ──
    display_table = underperforming_full[
        [
            "CustomerId",
            "Surname",
            "EstimatedSalary",
            "Balance",
            "ExpectedBalance",
            "MismatchPercent",
            "NumOfProducts",
            "Exited",
        ]
    ].rename(
        columns={
            "CustomerId": "Customer ID",
            "Surname": "Customer Name",
            "EstimatedSalary": "Salary (€)",
            "Balance": "Actual Balance (€)",
            "ExpectedBalance": "Expected Balance (€)",
            "MismatchPercent": "Mismatch (%)",
            "NumOfProducts": "Products Held",
            "Exited": "Churned",
        }
    )

    # ── Format number columns cleanly ──
    display_table["Salary (€)"] = display_table["Salary (€)"].round(0).astype(int)
    display_table["Actual Balance (€)"] = (
        display_table["Actual Balance (€)"].round(0).astype(int)
    )
    display_table["Expected Balance (€)"] = (
        display_table["Expected Balance (€)"].round(0).astype(int)
    )
    display_table["Churned"] = display_table["Churned"].map({0: "No", 1: "Yes"})

    # =========================================================
    # PAGINATION LOGIC
    # =========================================================

    rows_per_page = 10
    total_rows = len(display_table)
    total_pages = max((total_rows - 1) // rows_per_page + 1, 1)

    # Initialize page number in session state (persists across reruns)
    if "mismatch_page" not in st.session_state:
        st.session_state.mismatch_page = 1

    # ── Pagination controls row ──
    col_prev, col_info, col_next = st.columns([1, 3, 1])

    with col_prev:
        if st.button("⬅ Previous", key="mismatch_prev", use_container_width=True):
            if st.session_state.mismatch_page > 1:
                st.session_state.mismatch_page -= 1

    with col_info:
        st.markdown(
            f"""
         <div style="text-align:center; padding-top:0.4rem;
                    font-size:0.85rem; color:#475569; font-weight:600;">
            Page {st.session_state.mismatch_page} of {total_pages}
            &nbsp;·&nbsp; Showing {min(rows_per_page, total_rows)} of {total_rows} customers
          </div>
          """,
            unsafe_allow_html=True,
        )

    with col_next:
        if st.button("Next ➡", key="mismatch_next", use_container_width=True):
            if st.session_state.mismatch_page < total_pages:
                st.session_state.mismatch_page += 1

    # ── Slice the dataframe for the current page ──
    start_idx = (st.session_state.mismatch_page - 1) * rows_per_page
    end_idx = start_idx + rows_per_page

    page_table = display_table.iloc[start_idx:end_idx]

    # ── Display the paginated table ──
    st.dataframe(page_table, use_container_width=True, hide_index=True)

    # =========================================================
    # CSV DOWNLOAD — FULL TABLE (ALL CUSTOMERS, NOT JUST PAGE)
    # =========================================================

    csv_data = display_table.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Full Customer List (CSV)",
        data=csv_data,
        file_name="underperforming_customers_wallet_share_risk.csv",
        mime="text/csv",
        use_container_width=False,
    )

    # Finding Box

    mismatch_count = len(
        filtered_df[
            filtered_df["MismatchCategory"] == "Under-Performing (Low Balance Risk)"
        ]
    )

    mismatch_pct = round(mismatch_count / len(filtered_df) * 100, 2)

    # ── All calculations from current filtered_df ──
    total_filtered = len(filtered_df)
    mismatch_count = len(
        filtered_df[
            filtered_df["MismatchCategory"] == "Under-Performing (Low Balance Risk)"
        ]
    )
    mismatch_pct = (
        round((mismatch_count / total_filtered) * 100, 2) if total_filtered > 0 else 0
    )

    overperform_count = len(
        filtered_df[filtered_df["MismatchCategory"] == "Over-Performing (High Balance)"]
    )
    overperform_pct = (
        round((overperform_count / total_filtered) * 100, 1)
        if total_filtered > 0
        else 0
    )

    balanced_count = len(
        filtered_df[filtered_df["MismatchCategory"] == "Balanced / Expected Range"]
    )

    # ── Severity classification ──
    if mismatch_pct >= 30:
        severity_label = "🔴 Critical"
        severity_color = "#991B1B"
        urgency_text = (
            "This is a critical wallet-share risk. "
            "Immediate targeted campaigns with balance-building incentives "
            "(higher savings rates, cashback offers, fixed deposits) are strongly recommended."
        )
    elif mismatch_pct >= 15:
        severity_label = "🟡 Moderate"
        severity_color = "#92400E"
        urgency_text = (
            "This represents a moderate wallet-share risk. "
            "Proactive outreach with personalised balance-growth incentives "
            "should be initiated for this segment."
        )
    else:
        severity_label = "🟢 Low"
        severity_color = "#065F46"
        urgency_text = (
            "Wallet-share risk is currently low. "
            "Continue standard engagement monitoring and "
            "periodic balance-growth incentive campaigns."
        )

    # ── Over-performer insight (dynamic) ──
    if overperform_pct >= 20:
        overperform_text = (
            f"📈 <strong>{overperform_count:,} customers ({overperform_pct}%)</strong> "
            f"hold significantly <em>more</em> balance than expected — "
            f"a high-value loyalist segment worth protecting with "
            f"premium retention programs."
        )
    elif overperform_pct > 0:
        overperform_text = (
            f"📈 <strong>{overperform_count:,} customers ({overperform_pct}%)</strong> "
            f"hold more balance than expected — monitor for cross-sell opportunities."
        )
    else:
        overperform_text = ""

    # ── Pre-format all values into strings (safe from NoneType errors) ──
    mismatch_count_str = f"{mismatch_count:,}"
    mismatch_pct_str = f"{mismatch_pct:.2f}"
    balanced_count_str = f"{balanced_count:,}"
    total_str = f"{total_filtered:,}"

    # ── How severe is the balance shortfall? ──
    if mismatch_pct >= 30:
        shortfall_word = "critically below"
        confidence_word = "strongly confirmed"
        evidence_strength = "This is a high-confidence finding."
    elif mismatch_pct >= 15:
        shortfall_word = "significantly below"
        confidence_word = "confirmed"
        evidence_strength = "This pattern is consistent across the filtered segment."
    elif mismatch_pct >= 5:
        shortfall_word = "moderately below"
        confidence_word = "likely"
        evidence_strength = "Further monitoring is recommended to confirm this trend."
    else:
        shortfall_word = "slightly below"
        confidence_word = "possible but unconfirmed"
        evidence_strength = (
            "The current filter selection shows minimal wallet-share risk."
        )

    # ── How large is the avg mismatch gap in euros? ──
    avg_mismatch_euros = (
        round(
            filtered_df.loc[
                filtered_df["MismatchCategory"]
                == "Under-Performing (Low Balance Risk)",
                "BalanceMismatch",
            ].mean(),
            0,
        )
        if mismatch_count > 0
        else 0
    )

    avg_mismatch_str = f"€{abs(avg_mismatch_euros):,.0f}"

    # ── Build both lines fully dynamically ──
    line1 = (
        f"(<strong>{mismatch_pct_str}%</strong>) hold balance "
        f"<strong>{shortfall_word}</strong> "
        f"what their salary level would predict. "
        f"{evidence_strength}<br><br>"
    )

    line2 = (
        f"📊 These <strong>{mismatch_count_str}</strong> customers are on average "
        f"<strong>{avg_mismatch_str} short</strong> of their expected balance — "
        f"suggesting they likely maintain their primary banking relationship "
        f"elsewhere. Wallet-share risk is "
        f"<strong>{confidence_word}</strong> "
        f"for this segment.<br><br>"
    )

    # ── Build the finding box HTML using string concatenation ──
    finding_box_html = (
        '<div class="finding-box">'
        '<div class="finding-title">📋 Salary-Balance Mismatch Findings</div>'
        f'⚠ <strong style="color:{severity_color};">{severity_label} Risk</strong> — '
        f"<strong>{mismatch_count_str}</strong> customers " + line1 + line2
        # f"(<strong>{mismatch_pct_str}%</strong>) hold significantly less balance "
        # f"than expected for their salary level.<br><br>"
        # f"📊 These customers likely maintain their primary banking relationship "
        # f"elsewhere — a confirmed <strong>wallet-share risk</strong>. "
        # f"Of the remaining {total_str} customers, "
        # f"<strong>{balanced_count_str}</strong> fall within the expected range.<br><br>"
        + (f"{overperform_text}<br><br>" if overperform_text else "")
        + f"💡 <strong>Recommendation:</strong> {urgency_text}"
        + "</div>"
    )

    st.markdown(finding_box_html, unsafe_allow_html=True)

    # Identification of “at-risk premium customers”

    # st.markdown("""
    # <div class="section-header">
    # <span class="icon">💰</span>
    # <span class="title">Identification of “at-risk premium customers”</span>
    # </div>
    # """, unsafe_allow_html=True)

    st.markdown("### 📋 Identification of “at-risk premium customers")

    # sub_header(
    #   icon="⚠",
    #  title="At-Risk Premium Customers",
    # tag="Priority Alert"
    # )

    st.metric("At-Risk Premium Customers", len(at_risk_customers))

    st.markdown(
        f"""
    <div class="risk-chip">
        <div class="risk-number">{len(at_risk_customers)}</div>
        <div class="risk-label">At-Risk Premium Customers<br>
            <span style="font-weight:400; font-size:0.7rem; color:#B91C1C;">
                High-balance · Inactive · Immediate attention required
            </span>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
    <div style="font-size:0.8rem; font-weight:600; color:#991B1B;
                text-transform:uppercase; letter-spacing:0.08em;
                margin: 0.8rem 0 0.4rem 0;">
        ⚠️ Premium Disengaged Customers — Full List
    </div>
    """,
        unsafe_allow_html=True,
    )

    # =========================================================
    # AT-RISK PREMIUM CUSTOMERS — FORMATTED, PAGINATED, DOWNLOADABLE
    # =========================================================

    # chart_title("Premium Disengaged Customers — Full Register")

    # ── Select & rename columns for clean, professional display ──
    at_risk_display = (
        at_risk_customers[
            [
                "CustomerId",
                "Surname",
                "Balance",
                "EstimatedSalary",
                "NumOfProducts",
                "IsActiveMember",
                "Exited",
            ]
        ]
        .copy()
        .reset_index(drop=True)
    )

    at_risk_display = at_risk_display.rename(
        columns={
            "CustomerId": "Customer ID",
            "Surname": "Customer Name",
            "Balance": "Balance (€)",
            "EstimatedSalary": "Salary (€)",
            "NumOfProducts": "Products Held",
            "IsActiveMember": "Active Member",
            "Exited": "Churned",
        }
    )

    # ── Format columns cleanly ──
    at_risk_display["Balance (€)"] = at_risk_display["Balance (€)"].round(0).astype(int)
    at_risk_display["Salary (€)"] = at_risk_display["Salary (€)"].round(0).astype(int)
    at_risk_display["Active Member"] = at_risk_display["Active Member"].map(
        {0: "No", 1: "Yes"}
    )
    at_risk_display["Churned"] = at_risk_display["Churned"].map({0: "No", 1: "Yes"})

    # Sort by Balance descending — highest-value customers shown first
    at_risk_display = at_risk_display.sort_values(
        "Balance (€)", ascending=False
    ).reset_index(drop=True)

    # =========================================================
    # PAGINATION LOGIC
    # =========================================================

    rows_per_page = 10
    total_rows = len(at_risk_display)
    total_pages = max((total_rows - 1) // rows_per_page + 1, 1)

    if "atrisk_page" not in st.session_state:
        st.session_state.atrisk_page = 1

    # Keep page number valid if filters change the data size
    if st.session_state.atrisk_page > total_pages:
        st.session_state.atrisk_page = total_pages

    col_prev, col_info, col_next = st.columns([1, 3, 1])

    with col_prev:
        if st.button("⬅ Previous", key="atrisk_prev", use_container_width=True):
            if st.session_state.atrisk_page > 1:
                st.session_state.atrisk_page -= 1

    with col_info:
        start_display = (st.session_state.atrisk_page - 1) * rows_per_page + 1
        end_display = min(st.session_state.atrisk_page * rows_per_page, total_rows)
        st.markdown(
            f"""
        <div style="text-align:center; padding-top:0.4rem;
                    font-size:0.85rem; color:#475569; font-weight:600;">
            Page {st.session_state.atrisk_page} of {total_pages}
            &nbsp;·&nbsp; Showing {start_display}–{end_display} of {total_rows} customers
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col_next:
        if st.button("Next ➡", key="atrisk_next", use_container_width=True):
            if st.session_state.atrisk_page < total_pages:
                st.session_state.atrisk_page += 1

    # ── Slice for current page ──
    start_idx = (st.session_state.atrisk_page - 1) * rows_per_page
    end_idx = start_idx + rows_per_page

    page_table = at_risk_display.iloc[start_idx:end_idx]

    # ── Display formatted, paginated table ──
    st.dataframe(
        page_table,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Balance (€)": st.column_config.NumberColumn("Balance (€)", format="€%d"),
            "Salary (€)": st.column_config.NumberColumn("Salary (€)", format="€%d"),
            "Products Held": st.column_config.NumberColumn(
                "Products Held", format="%d"
            ),
        },
    )

    # =========================================================
    # CSV DOWNLOAD — FULL LIST (ALL CUSTOMERS, NOT JUST CURRENT PAGE)
    # =========================================================

    csv_data = at_risk_display.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Full Premium Disengaged Customer List (CSV)",
        data=csv_data,
        file_name="premium_disengaged_customers.csv",
        mime="text/csv",
        use_container_width=False,
    )
# =========================================================
# TAB 4 — RETENTION STRENGTH SCORING
# =========================================================

with tab4:

    module_header(
        icon="🔗",
        label="Module 4 · Relationship Depth Analysis",
        title="Retention Strength Scoring Panels",
    )

    # Measure Churn Stability Across Engagement Tiers
    # st.markdown("""
    # <div class="section-header">
    # <span class="icon">🔗</span>
    # <span class="title">Measure Curn Stability Across Enaggement Tiers</span>
    # </div>
    # """, unsafe_allow_html=True)
    st.markdown("### 📋 Measure Churn Stability Across Enaggement Tiers and Breakdown")
    # Create Engagement Tiers

    def engagement_tier(row):
        if row["IsActiveMember"] == 0 and row["NumOfProducts"] == 1:
            return "Low Engagement"
        elif row["IsActiveMember"] == 1 and row["NumOfProducts"] == 1:
            return "Medium Engagement"
        elif row["IsActiveMember"] == 1 and row["NumOfProducts"] >= 2:
            return "High Engagement"
        else:
            return "Other"

    df["EngagementTier"] = df.apply(engagement_tier, axis=1)

    # Calculate Churn Across Tiers

    tier_analysis = df.groupby("EngagementTier").agg(
        ChurnRate=("Exited", "mean"), CustomerCount=("Exited", "count")
    )
    tier_analysis["ChurnRate"] = tier_analysis["ChurnRate"] * 100
    print(tier_analysis)

    # stability across column

    # Sort tiers in logical order
    tier_order = ["Low Engagement", "Medium Engagement", "High Engagement", "Other"]

    tier_analysis = tier_analysis.reindex(tier_order).reset_index()

    # Add Retention Rate
    tier_analysis["RetentionRate"] = (100 - tier_analysis["ChurnRate"]).round(2)

    # Add Risk Label
    tier_analysis["RiskLevel"] = tier_analysis["ChurnRate"].apply(
        lambda x: (
            "🔴 High Risk"
            if x >= 30
            else "🟡 Medium Risk" if x >= 15 else "🟢 Low Risk"
        )
    )

    # Add Stability Direction
    tier_analysis["Stability"] = tier_analysis["ChurnRate"].apply(
        lambda x: "⬇ Improving" if x < 15 else "➡ Moderate" if x < 30 else "⬆ Critical"
    )

    # Bar  chart churn by tier

    fig_tier = px.bar(
        tier_analysis,
        x="EngagementTier",
        y="ChurnRate",
        color="ChurnRate",
        text="CustomerCount",
        title="Churn Rate Across Engagement Tiers",
        color_continuous_scale="RdYlGn_r",
        category_orders={"EngagementTier": tier_order},
    )

    fig_tier.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        xaxis=dict(showgrid=False, linecolor="#E2E8F0"),
        yaxis=dict(gridcolor="#F1F5F9", linecolor="#E2E8F0"),
        height=460,
    )
    fig_tier.update_traces(
        texttemplate="%{text:,} customers", width=0.43, textposition="outside"
    )

    # st.plotly_chart(fig_tier, use_container_width=True)

    # =========================================================
    # DYNAMIC FINDING — CHURN RATE ACROSS ENGAGEMENT TIERS
    # BAR CHART BREAKDOWN PANEL
    # =========================================================

    # ── Core best/worst ──
    best_tier = tier_analysis.loc[tier_analysis["ChurnRate"].idxmin()]
    worst_tier = tier_analysis.loc[tier_analysis["ChurnRate"].idxmax()]

    # ── Total customers in current filter ──
    total_tier_customers = tier_analysis["CustomerCount"].sum()

    # ── Customer share of each tier ──
    best_share = (
        round((best_tier["CustomerCount"] / total_tier_customers) * 100, 1)
        if total_tier_customers > 0
        else 0
    )

    worst_share = (
        round((worst_tier["CustomerCount"] / total_tier_customers) * 100, 1)
        if total_tier_customers > 0
        else 0
    )

    # ── Risk gap ──
    tier_gap = round(worst_tier["ChurnRate"] - best_tier["ChurnRate"], 2)

    # ── Gap severity ──
    if tier_gap >= 30:
        gap_word = "extreme"
        gap_action = (
            "The gap between tiers is very large — "
            "engagement improvement programs have very high ROI potential."
        )
    elif tier_gap >= 20:
        gap_word = "very large"
        gap_action = (
            "Investing in moving customers from low to high engagement "
            "tiers will deliver significant churn reduction."
        )
    elif tier_gap >= 10:
        gap_word = "significant"
        gap_action = (
            "Engagement improvement programs are justified "
            "given the churn differential between tiers."
        )
    else:
        gap_word = "moderate"
        gap_action = (
            "Tier-based churn differences are present but limited — "
            "other factors may also be influencing retention."
        )

    # ── High Engagement tier specific check ──
    high_eng_churn = safe_get_value(
        tier_analysis, "EngagementTier", "High Engagement", "ChurnRate"
    )
    high_eng_count = safe_get_value(
        tier_analysis, "EngagementTier", "High Engagement", "CustomerCount"
    )
    low_eng_churn = safe_get_value(
        tier_analysis, "EngagementTier", "Low Engagement", "ChurnRate"
    )

    # ── Tier lift sentence ──
    if high_eng_churn is not None and low_eng_churn is not None:
        tier_lift = round(low_eng_churn - high_eng_churn, 2)

        if tier_lift >= 25:
            lift_word = "dramatically"
        elif tier_lift >= 15:
            lift_word = "significantly"
        elif tier_lift >= 5:
            lift_word = "meaningfully"
        else:
            lift_word = "modestly"

        tier_lift_sentence = (
            f"Moving a customer from Low to High Engagement "
            f"{lift_word} reduces churn by "
            f"<strong>{tier_lift:.1f} percentage points</strong> "
            f"({low_eng_churn:.1f}% → {high_eng_churn:.1f}%)."
        )
    else:
        tier_lift_sentence = (
            "Full Low-to-High tier comparison unavailable "
            "under current filter selection."
        )

    # ── Pre-format all values ──
    best_tier_name = best_tier["EngagementTier"]
    best_churn_str = f"{best_tier['ChurnRate']:.2f}"
    best_count_str = f"{int(best_tier['CustomerCount']):,}"
    worst_tier_name = worst_tier["EngagementTier"]
    worst_churn_str = f"{worst_tier['ChurnRate']:.2f}"
    worst_count_str = f"{int(worst_tier['CustomerCount']):,}"
    tier_gap_str = f"{tier_gap:.2f}"
    best_share_str = f"{best_share:.1f}"
    worst_share_str = f"{worst_share:.1f}"

    # ── Build dynamic finding text for panel ──
    tier_bar_finding = (
        f"🟢 <strong>{best_tier_name}</strong> — "
        f"<strong>{best_churn_str}%</strong> churn "
        f"({best_count_str} customers, {best_share_str}% of base)."
        f" 🔴 <strong>{worst_tier_name}</strong> — "
        f"<strong>{worst_churn_str}%</strong> churn "
        f"({worst_count_str} customers, {worst_share_str}% of base). "
        f"The engagement risk gap is <strong>{gap_word}</strong> "
        f"at <strong>{tier_gap_str} pts</strong>. "
        f"{gap_action} "
        f"📌 {tier_lift_sentence}"
    )

    # ── Pass to render_breakdown_panel ──
    col_tier_chart, col_tier_panel = st.columns([7, 3])

    with col_tier_chart:
        # sub_header(
        #   icon="🪜",
        #  title="Churn Stability Across Engagement Tiers",
        # tag="Stability Analysis",
        # )
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig_tier, use_container_width=True)
        # st.markdown("</div>", unsafe_allow_html=True)

    with col_tier_panel:
        tier_analysis_ordered = (
            tier_analysis.set_index("EngagementTier").reindex(tier_order).reset_index()
        )
        tier_analysis_ordered = tier_analysis_ordered.dropna(subset=["ChurnRate"])

        render_breakdown_panel(
            data_df=tier_analysis_ordered,
            label_col="EngagementTier",
            value_col="ChurnRate",
            count_col="CustomerCount",
            panel_title="Engagement Ladder Breakdown",
            best_label=best_tier_name,
            worst_label=worst_tier_name,
            best_val=best_tier["ChurnRate"],
            worst_val=worst_tier["ChurnRate"],
            panel_height=460,
            finding_text=tier_bar_finding,  # ← fully dynamic
        )

    # =========================================================
    # CHURN STABILITY SUMMARY TABLE — PROPERLY FORMATTED
    # =========================================================

    sub_header(icon="📋", title="Churn Stability Summary Table", tag="Tier Detail")

    # ── Prepare display copy (don't modify original tier_analysis) ──
    tier_table = tier_analysis[
        [
            "EngagementTier",
            "ChurnRate",
            "RetentionRate",
            "CustomerCount",
            "RiskLevel",
            "Stability",
        ]
    ].copy()

    # ── Round numeric columns cleanly ──
    tier_table["ChurnRate"] = tier_table["ChurnRate"].round(2)
    tier_table["RetentionRate"] = tier_table["RetentionRate"].round(2)

    # ── Rename columns for professional display ──
    tier_table = tier_table.rename(
        columns={
            "EngagementTier": "Engagement Tier",
            "ChurnRate": "Churn Rate (%)",
            "RetentionRate": "Retention Rate (%)",
            "CustomerCount": "Customer Count",
            "RiskLevel": "Risk Level",
            "Stability": "Stability Direction",
        }
    )

    # ── Display with hidden index + proper formatting ──
    st.dataframe(
        tier_table,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Engagement Tier": st.column_config.TextColumn(
                "Engagement Tier", width="medium"
            ),
            "Churn Rate (%)": st.column_config.NumberColumn(
                "Churn Rate (%)", format="%.2f%%"
            ),
            "Retention Rate (%)": st.column_config.NumberColumn(
                "Retention Rate (%)", format="%.2f%%"
            ),
            "Customer Count": st.column_config.NumberColumn(
                "Customer Count", format="%d"
            ),
            "Risk Level": st.column_config.TextColumn("Risk Level", width="small"),
            "Stability Direction": st.column_config.TextColumn(
                "Stability Direction", width="small"
            ),
        },
    )
    # Finding Box
    best_tier = tier_analysis.loc[tier_analysis["ChurnRate"].idxmin()]
    worst_tier = tier_analysis.loc[tier_analysis["ChurnRate"].idxmax()]

    churn_drop = round(worst_tier["ChurnRate"] - best_tier["ChurnRate"], 2)

    # =========================================================
    # DYNAMIC CHURN STABILITY FINDING BOX
    # =========================================================

    # ── Get core tiers in ladder order (exclude 'Other') ──
    core_tiers = tier_analysis[
        tier_analysis["EngagementTier"].isin(
            ["Low Engagement", "Medium Engagement", "High Engagement"]
        )
    ].sort_values(
        "EngagementTier",
        key=lambda x: x.map(
            {"Low Engagement": 0, "Medium Engagement": 1, "High Engagement": 2}
        ),
    )

    core_available = len(core_tiers) == 3

    # ── Stability check ──
    if core_available:
        is_stable = core_tiers["ChurnRate"].is_monotonic_decreasing

        low_churn = core_tiers.loc[
            core_tiers["EngagementTier"] == "Low Engagement", "ChurnRate"
        ].values[0]

        med_churn = core_tiers.loc[
            core_tiers["EngagementTier"] == "Medium Engagement", "ChurnRate"
        ].values[0]

        high_churn = core_tiers.loc[
            core_tiers["EngagementTier"] == "High Engagement", "ChurnRate"
        ].values[0]

        # ── Step drops ──
        low_to_mid_drop = round(low_churn - med_churn, 2)
        mid_to_high_drop = round(med_churn - high_churn, 2)
        total_drop = round(low_churn - high_churn, 2)

        # ── Which step is bigger? ──
        if low_to_mid_drop > mid_to_high_drop:
            bigger_step = "Low → Medium"
            bigger_drop = low_to_mid_drop
            smaller_step = "Medium → High"
            smaller_drop = mid_to_high_drop
        else:
            bigger_step = "Medium → High"
            bigger_drop = mid_to_high_drop
            smaller_step = "Low → Medium"
            smaller_drop = low_to_mid_drop

        # ── Total drop magnitude ──
        if total_drop >= 25:
            drop_magnitude = "very high"
            drop_context = (
                "Engagement improvement programs have very strong "
                "evidence-based justification for this customer segment."
            )
        elif total_drop >= 15:
            drop_magnitude = "high"
            drop_context = (
                "Engagement-driven retention programs are clearly "
                "justified for this customer segment."
            )
        elif total_drop >= 8:
            drop_magnitude = "moderate"
            drop_context = (
                "Engagement programs show positive impact "
                "but other retention factors should also be considered."
            )
        else:
            drop_magnitude = "low"
            drop_context = (
                "Engagement tier alone shows limited churn impact "
                "under current filter conditions — "
                "investigate other retention drivers."
            )

        # ── Stability verdict wording ──
        if is_stable:
            verdict_icon = "✅"
            verdict_color = "#059669"
            verdict_heading = "Stable Retention Ladder Confirmed"
            verdict_detail = (
                "Churn decreases at every step of the engagement ladder — "
                "Low → Medium → High — with no reversals. "
                "This mathematically validates the ladder hypothesis."
            )
        else:
            verdict_icon = "⚠"
            verdict_color = "#D97706"
            verdict_heading = "Partial Stability — Pattern Interrupted"
            verdict_detail = (
                "Churn does not decrease consistently at every tier step. "
                "There is at least one reversal in the ladder — "
                "the current filter selection may be isolating "
                "a customer subset where engagement alone does not "
                "fully explain churn behaviour."
            )

        # ── Other tier check ──
        other_churn = safe_get_value(
            tier_analysis, "EngagementTier", "Other", "ChurnRate"
        )
        other_count = safe_get_value(
            tier_analysis, "EngagementTier", "Other", "CustomerCount"
        )

        if other_churn is not None:
            other_sentence = (
                f"📋 <strong>Other Tier Note:</strong> "
                f"{int(other_count):,} customers fall outside the "
                f"core 3-tier ladder classification — "
                f"their churn rate is <strong>{other_churn:.1f}%</strong>. "
                f"These customers may need a separate segmentation review."
            )
        else:
            other_sentence = ""

        # ── Pre-format all values ──
        low_str = f"{low_churn:.2f}"
        med_str = f"{med_churn:.2f}"
        high_str = f"{high_churn:.2f}"
        total_drop_str = f"{total_drop:.2f}"
        bigger_drop_str = f"{bigger_drop:.2f}"
        smaller_drop_str = f"{smaller_drop:.2f}"

        # ── Build each paragraph ──
        verdict_block = (
            f'<span style="color:{verdict_color};font-weight:700;">'
            f"{verdict_icon} {verdict_heading}</span><br>"
            f"{verdict_detail}<br><br>"
        )

        ladder_block = (
            f"📊 <strong>Ladder Progression:</strong><br>"
            f"Low Engagement: <strong>{low_str}%</strong> → "
            f"Medium Engagement: <strong>{med_str}%</strong> → "
            f"High Engagement: <strong>{high_str}%</strong><br>"
            f"Total churn reduction Low→High: "
            f"<strong>{total_drop_str} pts</strong> "
            f"(<strong>{drop_magnitude}</strong> impact).<br><br>"
        )

        step_block = (
            f"🔍 <strong>Biggest Single Step:</strong> "
            f"<strong>{bigger_step}</strong> delivers the largest drop "
            f"(<strong>{bigger_drop_str} pts</strong>) vs "
            f"{smaller_step} ({smaller_drop_str} pts) — "
            f"prioritise the {bigger_step} transition in "
            f"engagement programs.<br><br>"
        )

        context_block = (
            f"💡 <strong>Business Implication:</strong> "
            f"{drop_context}" + (f"<br><br>{other_sentence}" if other_sentence else "")
        )

    else:
        # ── Fallback when all 3 core tiers not present ──
        verdict_block = (
            "⚠ <strong>Stability Check Unavailable:</strong> "
            "All three core engagement tiers (Low, Medium, High) "
            "must be present in the filter selection to run the "
            "stability analysis.<br><br>"
        )
        ladder_block = ""
        step_block = ""
        context_block = (
            "💡 Adjust your Engagement Profile filter to include "
            "all three core tiers for a complete stability assessment."
        )

    # ── Assemble full finding box ──
    stability_finding_html = (
        '<div class="finding-box">'
        '<div class="finding-title">📋 Churn Stability Findings</div>'
        + verdict_block
        + ladder_block
        + step_block
        + context_block
        + "</div>"
    )

    st.markdown(stability_finding_html, unsafe_allow_html=True)

    # Identify engagement thresholds linked to retention

    st.markdown("###  Identify Engagement Thresholds Linked To Retention ")

    relationship_analysis = (
        filtered_df.groupby("RelationshipStrengthIndex")
        .agg(ChurnRate=("Exited", "mean"), CustomerCount=("Exited", "count"))
        .reset_index()
    )

    relationship_analysis["ChurnRate"] = relationship_analysis["ChurnRate"] * 100

    sticky_analysis = (
        filtered_df.groupby("RetentionProfile")
        .agg(ChurnRate=("Exited", "mean"), CustomerCount=("Exited", "count"))
        .reset_index()
    )

    sticky_analysis["ChurnRate"] = sticky_analysis["ChurnRate"] * 100

    # =========================================================
    # CHART 1 — Relationship Strength vs Churn + Breakdown
    # =========================================================

    # ── Fix: convert numeric index to labeled category (kills color bar) ──
    relationship_analysis["RelationshipLabel"] = "Score " + relationship_analysis[
        "RelationshipStrengthIndex"
    ].astype(str)

    fig6 = px.bar(
        relationship_analysis,
        x="RelationshipLabel",
        y="ChurnRate",
        color="RelationshipLabel",  # ← categorical now, not numeric
        text="CustomerCount",
        title="Relationship Strength vs Churn",
        color_discrete_sequence=[
            "#DC2626",
            "#D97706",
            "#60A5FA",
            "#003299",
        ],  # red→amber→blue→navy as score rises
    )

    fig6.update_layout(
        height=420,
        bargap=0.35,  # ← controls bar width
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        margin=dict(t=50, b=20, l=10, r=10),
        xaxis=dict(
            showgrid=False, linecolor="#E2E8F0", title="Relationship Strength Score"
        ),
        yaxis=dict(
            showgrid=True,
            gridwidth=2,
            gridcolor="#F1F5F9",
            linecolor="#E2E8F0",
            title="Churn Rate (%)",
        ),
        showlegend=False,  # x-axis labels already say "Score 0/1/2/3"
    )

    fig6.update_traces(
        textposition="outside", textfont_size=11, width=0.33, texttemplate="%{text:,}"
    )

    # =========================================================
    # CHART 2 — Sticky Customer Retention Analysis
    # =========================================================

    # ── Fix: line-break long labels to prevent overlap ──
    sticky_analysis["RetentionProfile"] = sticky_analysis["RetentionProfile"].replace(
        {
            "Sticky Customer": "Sticky<br>Customer",
            "Non-Sticky Customer": "Non-Sticky<br>Customer",
        }
    )

    fig7 = px.bar(
        sticky_analysis,
        x="RetentionProfile",
        y="ChurnRate",
        #    markers=True,
        color="RetentionProfile",
        text="CustomerCount",
        title="Sticky Customer Retention Analysis",
        color_discrete_sequence=["#003299", "#FFD700"],
    )

    fig7.update_layout(
        height=420,
        bargap=0.55,  # ← only 2 bars, so more gap looks cleaner
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(font=dict(size=14, color="#001A57", family="Inter"), x=0.01),
        margin=dict(t=50, b=40, l=10, r=10),  # extra bottom margin for 2-line labels
        xaxis=dict(showgrid=False, gridwidth=3, linecolor="#E2E8F0", title=None),
        yaxis=dict(
            showgrid=True,
            gridwidth=2,
            gridcolor="#F1F5F9",
            linecolor="#E2E8F0",
            title="Churn Rate (%)",
        ),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        showlegend=False,
    )

    fig7.update_traces(
        textposition="outside", textfont_size=11, width=0.27, texttemplate="%{text:,}"
    )

    # =========================================================
    # DYNAMIC FINDING — RELATIONSHIP STRENGTH VS CHURN
    # BREAKDOWN PANEL
    # =========================================================

    # ── Core best/worst ──
    best_rel = relationship_analysis.loc[relationship_analysis["ChurnRate"].idxmin()]
    worst_rel = relationship_analysis.loc[relationship_analysis["ChurnRate"].idxmax()]

    # ── Total customers ──
    total_rel_customers = relationship_analysis["CustomerCount"].sum()

    # ── Customer shares ──
    best_rel_share = (
        round((best_rel["CustomerCount"] / total_rel_customers) * 100, 1)
        if total_rel_customers > 0
        else 0
    )

    worst_rel_share = (
        round((worst_rel["CustomerCount"] / total_rel_customers) * 100, 1)
        if total_rel_customers > 0
        else 0
    )

    # ── Overall risk gap ──
    rel_gap = round(worst_rel["ChurnRate"] - best_rel["ChurnRate"], 2)

    # ── Check monotonic decrease (score↑ = churn↓) ──
    rel_sorted = relationship_analysis.sort_values("RelationshipStrengthIndex")
    is_monotonic = rel_sorted["ChurnRate"].is_monotonic_decreasing

    # ── Calculate churn drop per score point ──
    score_range = (
        rel_sorted["RelationshipStrengthIndex"].max()
        - rel_sorted["RelationshipStrengthIndex"].min()
    )
    churn_drop_per_point = round(rel_gap / score_range, 2) if score_range > 0 else 0

    # ── Score 0 vs Score 3 specific comparison ──
    churn_score_0 = safe_get_value(
        relationship_analysis, "RelationshipStrengthIndex", 0, "ChurnRate"
    )
    churn_score_3 = safe_get_value(
        relationship_analysis, "RelationshipStrengthIndex", 3, "ChurnRate"
    )

    # ── Gap severity word ──
    if rel_gap >= 30:
        gap_word = "extremely strong"
        gap_action = (
            "Relationship depth is a dominant retention lever — "
            "investment in deepening customer relationships "
            "has very high ROI justification."
        )
    elif rel_gap >= 20:
        gap_word = "very strong"
        gap_action = (
            "Relationship-deepening programs (activity + "
            "product cross-sell + balance growth) are "
            "strongly justified by this data."
        )
    elif rel_gap >= 10:
        gap_word = "meaningful"
        gap_action = (
            "Relationship depth shows clear retention impact — "
            "prioritise moving Score 0/1 customers toward Score 2/3."
        )
    else:
        gap_word = "modest"
        gap_action = (
            "Relationship depth shows limited standalone impact "
            "under current filter conditions."
        )

    # ── Monotonic sentence ──
    if is_monotonic:
        monotonic_sentence = (
            "✅ Churn decreases <strong>consistently</strong> "
            "at every score level — the relationship strength "
            "index is a <strong>reliable</strong> churn predictor."
        )
    else:
        monotonic_sentence = (
            "⚠ Churn does not decrease consistently at "
            "every score level — the pattern has at least "
            "one reversal under the current filter selection."
        )

    # ── Score 0 vs 3 comparison sentence ──
    if churn_score_0 is not None and churn_score_3 is not None:
        extreme_gap = round(churn_score_0 - churn_score_3, 2)
        score_sentence = (
            f"Score 0 customers churn at "
            f"<strong>{churn_score_0:.1f}%</strong> vs "
            f"Score 3 at <strong>{churn_score_3:.1f}%</strong> — "
            f"a <strong>{extreme_gap:.1f} pt</strong> reduction "
            f"across the full relationship depth spectrum."
        )
    else:
        score_sentence = (
            "Full Score 0→3 comparison unavailable " "under current filter selection."
        )

    # ── Churn drop per point sentence ──
    if churn_drop_per_point >= 10:
        per_point_word = "very high"
    elif churn_drop_per_point >= 5:
        per_point_word = "significant"
    else:
        per_point_word = "moderate"

    # ── Pre-format all values ──
    best_rel_name = best_rel["RelationshipLabel"]
    best_rel_churn = f"{best_rel['ChurnRate']:.2f}"
    best_rel_count = f"{int(best_rel['CustomerCount']):,}"
    worst_rel_name = worst_rel["RelationshipLabel"]
    worst_rel_churn = f"{worst_rel['ChurnRate']:.2f}"
    worst_rel_count = f"{int(worst_rel['CustomerCount']):,}"
    rel_gap_str = f"{rel_gap:.2f}"
    per_point_str = f"{churn_drop_per_point:.1f}"
    best_share_str = f"{best_rel_share:.1f}"
    worst_share_str = f"{worst_rel_share:.1f}"

    # ── Build dynamic finding text ──
    rel_panel_finding = (
        f"🟢 <strong>{best_rel_name}</strong> — "
        f"<strong>{best_rel_churn}%</strong> churn "
        f"({best_rel_count} customers, {best_share_str}% of base). "
        f"🔴 <strong>{worst_rel_name}</strong> — "
        f"<strong>{worst_rel_churn}%</strong> churn "
        f"({worst_rel_count} customers, {worst_share_str}% of base). "
        f"The relationship-churn link is <strong>{gap_word}</strong> "
        f"({rel_gap_str} pts gap). "
        f"Each score point reduces churn by approximately "
        f"<strong>{per_point_str} pts</strong> "
        f"(<strong>{per_point_word}</strong> impact). "
        f"{gap_action} "
        f"📌 {monotonic_sentence} "
        f"📊 {score_sentence}"
    )

    chart_title("Relationship Strength vs Churn and Breakdown")
    # ── Render chart + panel ──
    col_rel_chart, col_rel_panel = st.columns([7, 3])

    with col_rel_chart:

        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig6, use_container_width=True)
        # st.markdown("</div>", unsafe_allow_html=True)

    with col_rel_panel:
        render_breakdown_panel(
            data_df=relationship_analysis,
            label_col="RelationshipLabel",
            value_col="ChurnRate",
            count_col="CustomerCount",
            panel_title="Relationship Score Breakdown",
            best_label=best_rel_name,
            worst_label=worst_rel_name,
            best_val=best_rel["ChurnRate"],
            worst_val=worst_rel["ChurnRate"],
            panel_height=420,
            finding_text=rel_panel_finding,  # ← fully dynamic
        )

    # st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

    # =========================================================
    # RENDER — Chart 2 + Breakdown Panel
    # =========================================================

    # =========================================================
    # DYNAMIC FINDING — STICKY CUSTOMER RETENTION ANALYSIS
    # BREAKDOWN PANEL
    # =========================================================

    # ── Calculate directly from filtered_df (most reliable) ──
    sticky_mask = (filtered_df["IsActiveMember"] == 1) & (
        filtered_df["NumOfProducts"] >= 2
    )

    sticky_df = filtered_df[sticky_mask]
    nonsticky_df = filtered_df[~sticky_mask]

    total_sticky = len(sticky_df)
    total_nonstick = len(nonsticky_df)
    total_all = total_sticky + total_nonstick

    # ── Guard against empty segments ──
    sticky_available = total_sticky > 0
    nonsticky_available = total_nonstick > 0

    if sticky_available:
        sticky_churn = round(sticky_df["Exited"].mean() * 100, 2)
        sticky_share = round((total_sticky / total_all) * 100, 1)
    else:
        sticky_churn = None
        sticky_share = 0

    if nonsticky_available:
        nonsticky_churn = round(nonsticky_df["Exited"].mean() * 100, 2)
        nonsticky_share = round((total_nonstick / total_all) * 100, 1)
    else:
        nonsticky_churn = None
        nonsticky_share = 0

    # ── Both available — full comparison ──
    if sticky_churn is not None and nonsticky_churn is not None:

        sticky_gap = round(nonsticky_churn - sticky_churn, 2)

        # ── Protection strength word ──
        if sticky_gap >= 20:
            protection_word = "dramatically"
            protection_icon = "🛡"
            value_sentence = (
                "Being a sticky customer is one of the strongest "
                "individual retention signals in this dataset."
            )
        elif sticky_gap >= 10:
            protection_word = "significantly"
            protection_icon = "🛡"
            value_sentence = (
                "Sticky customer status is a reliable "
                "retention indicator worth targeting."
            )
        else:
            protection_word = "modestly"
            protection_icon = "📊"
            value_sentence = (
                "The sticky customer advantage is present "
                "but limited under current filter conditions."
            )

        # ── Sticky customer base size assessment ──
        if sticky_share >= 40:
            base_word = "strong"
            base_comment = (
                "A healthy proportion of customers already " "exhibit sticky behaviour."
            )
        elif sticky_share >= 25:
            base_word = "moderate"
            base_comment = (
                "There is meaningful headroom to grow the "
                "sticky customer base through activation "
                "and cross-sell programs."
            )
        else:
            base_word = "small"
            base_comment = (
                "The sticky customer base is relatively small — "
                "significant opportunity exists to convert "
                "non-sticky customers through engagement initiatives."
            )

        # ── Retention rate comparison ──
        sticky_ret = round(100 - sticky_churn, 1)
        nonsticky_ret = round(100 - nonsticky_churn, 1)

        # ── Pre-format all values ──
        sticky_churn_str = f"{sticky_churn:.2f}"
        nonsticky_churn_str = f"{nonsticky_churn:.2f}"
        sticky_gap_str = f"{sticky_gap:.2f}"
        sticky_count_str = f"{total_sticky:,}"
        nonsticky_count_str = f"{total_nonstick:,}"
        sticky_share_str = f"{sticky_share:.1f}"
        nonsticky_share_str = f"{nonsticky_share:.1f}"
        sticky_ret_str = f"{sticky_ret:.1f}"
        nonsticky_ret_str = f"{nonsticky_ret:.1f}"
        total_str = f"{total_all:,}"

        # ── Build finding text ──
        sticky_panel_finding = (
            f"{protection_icon} Sticky customers churn at "
            f"<strong>{sticky_churn_str}%</strong> vs "
            f"<strong>{nonsticky_churn_str}%</strong> "
            f"for non-sticky — <strong>{protection_word}</strong> "
            f"lower by <strong>{sticky_gap_str} pts</strong>. "
            f"Retention rates: sticky <strong>{sticky_ret_str}%</strong> "
            f"vs non-sticky <strong>{nonsticky_ret_str}%</strong>. "
            f"📊 Sticky customers: <strong>{sticky_count_str}</strong> "
            f"({sticky_share_str}% of {total_str}) — "
            f"a <strong>{base_word}</strong> base. "
            f"{base_comment} "
            f"💡 {value_sentence}"
        )

    # ── Fallback when one segment is missing ──
    elif not sticky_available:
        sticky_panel_finding = (
            "⚠ No sticky customers (Active + 2+ products) present "
            "in the current filter selection. Adjust the Engagement "
            "Profile or Number of Products filter to include "
            "this segment."
        )
    else:
        sticky_panel_finding = (
            "⚠ No non-sticky customers present in the current "
            "filter selection. Adjust filters to enable "
            "the sticky vs non-sticky comparison."
        )

    st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)
    chart_title("Sticky Customer Retention Analysis And Breakdown")
    # ── Render chart + panel ──
    col_sticky_chart, col_sticky_panel = st.columns([7, 3])

    with col_sticky_chart:
        # chart_title("Sticky Customer Retention Analysis")
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig7, use_container_width=True)
        # st.markdown("</div>", unsafe_allow_html=True)

    with col_sticky_panel:

        best_sticky = sticky_analysis.loc[sticky_analysis["ChurnRate"].idxmin()]
        worst_sticky = sticky_analysis.loc[sticky_analysis["ChurnRate"].idxmax()]

        render_breakdown_panel(
            data_df=sticky_analysis,
            label_col="RetentionProfile",
            value_col="ChurnRate",
            count_col="CustomerCount",
            panel_title="Sticky vs Non-Sticky Breakdown",
            best_label=best_sticky["RetentionProfile"].replace("<br>", " "),
            worst_label=worst_sticky["RetentionProfile"].replace("<br>", " "),
            best_val=best_sticky["ChurnRate"],
            worst_val=worst_sticky["ChurnRate"],
            panel_height=420,
            finding_text=sticky_panel_finding,  # ← fully dynamic
        )

    st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)
    #    chart_title("Sticky Customer Retention Analysis and Breakdown")

    # chart_title("Relationship Stregth Vs Churn and Sticky Customer Retention Analysis")

    best_relationship = relationship_analysis.loc[
        relationship_analysis["ChurnRate"].idxmin()
    ]

    worst_relationship = relationship_analysis.loc[
        relationship_analysis["ChurnRate"].idxmax()
    ]

    engagement_analysis_exec = (
        filtered_df.groupby("EngagementProfile")
        .agg(ChurnRate=("Exited", "mean"))
        .reset_index()
    )

    engagement_analysis_exec["ChurnRate"] = engagement_analysis_exec["ChurnRate"] * 100

    best_profile_exec = engagement_analysis_exec.loc[
        engagement_analysis_exec["ChurnRate"].idxmin()
    ]

    worst_profile_exec = engagement_analysis_exec.loc[
        engagement_analysis_exec["ChurnRate"].idxmax()
    ]

    # Product Adaption Threshod

    product_threshold = (
        filtered_df.groupby("NumOfProducts")["Exited"].mean().reset_index()
    )

    product_threshold["Exited"] *= 100

    figpad = px.line(
        product_threshold,
        x="NumOfProducts",
        y="Exited",
        markers=True,
        title="Product Adoption Threshold vs Churn",
    )

    # Activity vs churn

    activity_threshold = (
        filtered_df.groupby("IsActiveMember")["Exited"].mean().reset_index()
    )

    activity_threshold["Exited"] *= 100

    activity_threshold["ActivityLabel"] = activity_threshold["IsActiveMember"].map(
        {0: "Inactive", 1: "Active"}
    )

    figat = px.bar(
        activity_threshold,
        x="ActivityLabel",
        y="Exited",
        color="ActivityLabel",
        title="Activity Status vs Churn",
        color_discrete_map={"Active": "#003299", "Inactive": "#DC2626"},
    )

    figat.update_layout(
        xaxis_title="Activity Status",
        bargap=0.56,
        yaxis_title="Churn Rate (%)",
        showlegend=False,  # x-axis labels already say Active/Inactive, legend is redundant
    )

    figat.update_traces(width=0.45)
    # Engagement heatmap
    threshold_heatmap = (
        pd.pivot_table(
            filtered_df,
            values="Exited",
            index="IsActiveMember",
            columns="NumOfProducts",
            aggfunc="mean",
        )
        * 100
    )

    figeh = px.imshow(
        threshold_heatmap,
        text_auto=".1f",
        color_continuous_scale="RdYlGn_r",
        height=400,
        title="Engagement Threshold Heatmap",
    )

    # THreshold segment bar chart

    # Create segment column

    threshold_segment = filtered_df.copy()

    threshold_segment["ThresholdSegment"] = (
        threshold_segment["IsActiveMember"].map({0: "Inactive", 1: "Active"})
        + " | "
        + threshold_segment["NumOfProducts"].astype(str)
        + " Product(s)"
    )

    # Calculate churn rate
    segment_threshold = (
        threshold_segment.groupby("ThresholdSegment")
        .agg(ChurnRate=("Exited", "mean"), CustomerCount=("Exited", "count"))
        .reset_index()
    )

    segment_threshold["ChurnRate"] = (segment_threshold["ChurnRate"] * 100).round(2)

    fig_threshold = px.bar(
        segment_threshold,
        x="ThresholdSegment",
        y="ChurnRate",
        color="ChurnRate",
        text="CustomerCount",
        title="Retention Threshold Analysis by Customer Segment",
        color_continuous_scale="RdYlGn_r",
    )

    fig_threshold.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Inter", size=12, color="#334155"),
        title=dict(
            text="Retention Threshold Analysis by Customer Segment",
            x=0.01,
            font=dict(size=16, color="#001A57"),
        ),
        xaxis_title="Customer Segment",
        yaxis_title="Churn Rate (%)",
        yaxis=dict(gridcolor="#F1F5F9"),
        showlegend=False,
        height=500,
    )

    fig_threshold.update_traces(texttemplate="%{text:,}", textposition="outside")

    # =========================================================
    # IDENTIFY ENGAGEMENT THRESHOLDS LINKED TO RETENTION
    # =========================================================

    # sub_header(
    # icon="🎯",
    # title="Engagement Thresholds Linked to Retention",
    # tag="Threshold Analysis"
    # )

    # ── PRIMARY CHART — Heatmap (full width, combined effect) ──
    # st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)
    chart_title("Combined Effect — Activity × Product Count Heatmap")
    # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.plotly_chart(figeh, use_container_width=True)
    # st.markdown('</div>', unsafe_allow_html=True)

    # ── Compact insight strip below heatmap (not a side panel) ──
    heatmap_flat = threshold_heatmap.stack().reset_index()
    heatmap_flat.columns = ["IsActiveMember", "NumOfProducts", "ChurnRate"]

    safest_cell = heatmap_flat.loc[heatmap_flat["ChurnRate"].idxmin()]
    riskiest_cell = heatmap_flat.loc[heatmap_flat["ChurnRate"].idxmax()]

    safest_label = (
        "Active" if safest_cell["IsActiveMember"] == 1 else "Inactive"
    ) + f" + {int(safest_cell['NumOfProducts'])} Product(s)"
    riskiest_label = (
        "Active" if riskiest_cell["IsActiveMember"] == 1 else "Inactive"
    ) + f" + {int(riskiest_cell['NumOfProducts'])} Product(s)"

    st.markdown(
        '<div style="display:flex; gap:1rem; margin-top:0.8rem;">'
        '<div style="flex:1; background:#ECFDF5; border:1px solid #A7F3D0; '
        'border-radius:10px; padding:0.9rem 1.2rem;">'
        '<div style="font-size:0.7rem; font-weight:700; color:#065F46; '
        'text-transform:uppercase; letter-spacing:0.07em; margin-bottom:0.4rem;">'
        "🟢 Safest Combination</div>"
        f'<div style="font-size:0.95rem; font-weight:700; color:#065F46;">{safest_label}</div>'
        f'<div style="font-size:0.78rem; color:#047857; margin-top:0.2rem;">'
        f'{safest_cell["ChurnRate"]:.1f}% churn rate</div>'
        "</div>"
        '<div style="flex:1; background:#FEF2F2; border:1px solid #FECACA; '
        'border-radius:10px; padding:0.9rem 1.2rem;">'
        '<div style="font-size:0.7rem; font-weight:700; color:#991B1B; '
        'text-transform:uppercase; letter-spacing:0.07em; margin-bottom:0.4rem;">'
        "🔴 Riskiest Combination</div>"
        f'<div style="font-size:0.95rem; font-weight:700; color:#991B1B;">{riskiest_label}</div>'
        f'<div style="font-size:0.78rem; color:#B91C1C; margin-top:0.2rem;">'
        f'{riskiest_cell["ChurnRate"]:.1f}% churn rate</div>'
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    # ── [your safest/riskiest insight cards from earlier go here] ──

    st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)
    chart_title("Segment Ranking — Combined Threshold View And Breakdown")
    # ── SECONDARY CHART — Ranked segment bar + breakdown panel ──
    col_thresh_chart, col_thresh_panel = st.columns([7, 3])
    with col_thresh_chart:

        st.plotly_chart(fig_threshold, use_container_width=True)
    with col_thresh_panel:
        best_seg = segment_threshold.loc[segment_threshold["ChurnRate"].idxmin()]
        worst_seg = segment_threshold.loc[segment_threshold["ChurnRate"].idxmax()]

        # st.markdown("<div style='height:2.3rem;'></div>", unsafe_allow_html=True)

        #
        # =========================================================
        # DYNAMIC FINDING FOR RETENTION THRESHOLD BREAKDOWN PANEL
        # =========================================================

        # ── Best and worst segments ──
        best_seg = segment_threshold.loc[segment_threshold["ChurnRate"].idxmin()]
        worst_seg = segment_threshold.loc[segment_threshold["ChurnRate"].idxmax()]

        # ── Total customers in current filter ──
        total_seg_customers = segment_threshold["CustomerCount"].sum()

        # ── Best segment customer share ──
        best_share = (
            round((best_seg["CustomerCount"] / total_seg_customers) * 100, 1)
            if total_seg_customers > 0
            else 0
        )

        worst_share = (
            round((worst_seg["CustomerCount"] / total_seg_customers) * 100, 1)
            if total_seg_customers > 0
            else 0
        )

        # ── Risk gap between best and worst ──
        seg_gap = round(worst_seg["ChurnRate"] - best_seg["ChurnRate"], 2)

        # ── Gap severity word ──
        if seg_gap >= 40:
            gap_word = "extreme"
            gap_action = "Urgent intervention required for the highest-risk segment."
        elif seg_gap >= 25:
            gap_word = "very large"
            gap_action = "Targeted retention campaigns should prioritize the highest-risk segment immediately."
        elif seg_gap >= 15:
            gap_word = "significant"
            gap_action = (
                "Retention investment should be directed toward high-risk segments."
            )
        else:
            gap_word = "moderate"
            gap_action = (
                "Continue monitoring all segments with standard engagement programs."
            )

        # ── Check if Active|2 Products exists — the key threshold segment ──
        active_2_churn = safe_get_value(
            segment_threshold, "ThresholdSegment", "Active | 2 Product(s)", "ChurnRate"
        )
        active_2_count = safe_get_value(
            segment_threshold,
            "ThresholdSegment",
            "Active | 2 Product(s)",
            "CustomerCount",
        )

        # ── Threshold segment sentence ──
        if active_2_churn is not None:
            if active_2_churn <= 12:
                threshold_strength = "strongly confirms"
                threshold_advice = "Scale this profile across the customer base."
            elif active_2_churn <= 20:
                threshold_strength = "confirms"
                threshold_advice = (
                    "Prioritise moving single-product active customers to 2 products."
                )
            else:
                threshold_strength = "partially supports"
                threshold_advice = "Review engagement quality alongside product count."

            threshold_sentence = (
                f"Active | 2 Product(s) customers churn at only "
                f"<strong>{active_2_churn:.1f}%</strong> "
                f"({int(active_2_count):,} customers) — "
                f"this <strong>{threshold_strength}</strong> the "
                f"activation + cross-sell threshold hypothesis. "
                f"{threshold_advice}"
            )
        else:
            threshold_sentence = (
                "Active | 2 Product(s) segment not present in "
                "current filter selection — adjust filters to "
                "evaluate the critical threshold segment."
            )

        # ── Pre-format all values ──
        best_seg_name = best_seg["ThresholdSegment"]
        best_churn_str = f"{best_seg['ChurnRate']:.2f}"
        best_count_str = f"{int(best_seg['CustomerCount']):,}"
        worst_seg_name = worst_seg["ThresholdSegment"]
        worst_churn_str = f"{worst_seg['ChurnRate']:.2f}"
        worst_count_str = f"{int(worst_seg['CustomerCount']):,}"
        seg_gap_str = f"{seg_gap:.2f}"
        best_share_str = f"{best_share:.1f}"
        worst_share_str = f"{worst_share:.1f}"

        # ── Build dynamic finding text ──
        threshold_panel_finding = (
            f"🟢 <strong>{best_seg_name}</strong> — "
            f"<strong>{best_churn_str}%</strong> churn "
            f"({best_count_str} customers, {best_share_str}% of base). "
            f"🔴 <strong>{worst_seg_name}</strong> — "
            f"<strong>{worst_churn_str}%</strong> churn "
            f"({worst_count_str} customers, {worst_share_str}% of base). "
            f"The risk gap is <strong>{gap_word}</strong> at "
            f"<strong>{seg_gap_str} pts</strong>. "
            f"{gap_action} "
            f"📌 {threshold_sentence}"
        )

        # ── Pass to breakdown panel ──
        render_breakdown_panel(
            data_df=segment_threshold,
            label_col="ThresholdSegment",
            value_col="ChurnRate",
            count_col="CustomerCount",
            panel_title="Segment Churn Ranking",
            best_label=best_seg_name,
            worst_label=worst_seg_name,
            best_val=best_seg["ChurnRate"],
            worst_val=worst_seg["ChurnRate"],
            panel_height=500,
            finding_text=threshold_panel_finding,
        )
    st.markdown(
        """
    <div style="font-size:0.85rem; color:#475569; margin-bottom:1rem; line-height:1.7;">
    This analysis identifies the exact combination of <strong>activity status</strong>
    and <strong>product count</strong> where churn risk crosses a critical threshold.
    The heatmap  shows the combined effect; the two charts beneath it isolate
    each factor individually to confirm which variable drives the threshold more strongly.
     </div>
     """,
        unsafe_allow_html=True,
    )

    # render_breakdown_panel(...)   # your existing code

    st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

    # ── SUPPORTING EVIDENCE — Isolate each variable individually ──
    st.markdown(
        """
    <div style="font-size:0.78rem; font-weight:700; color:#003299;
            text-transform:uppercase; letter-spacing:0.08em; margin-bottom:0.8rem;">
    🔍 Decomposition — Isolating Each Driver
    </div>
    """,
        unsafe_allow_html=True,
    )

    colpt, colat = st.columns([6, 4])

    with colpt:
        chart_title("Product Count Alone vs Churn")
        figpad.update_layout(height=380)
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(figpad, use_container_width=True)
        # st.markdown('</div>', unsafe_allow_html=True)
        # st.plotly_chart(figpad, use_container_width=True)

    with colat:
        chart_title("Activity Status Alone vs Churn")
        figat.update_layout(height=380)
        # st.plotly_chart(figat, use_container_width=True)
        # st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(figat, use_container_width=True)
        # st.markdown('</div>', unsafe_allow_html=True)

    # ── Decomposition finding — which factor matters MORE? ──
    product_swing = round(
        product_threshold["Exited"].max() - product_threshold["Exited"].min(), 2
    )
    activity_swing = round(
        activity_threshold["Exited"].max() - activity_threshold["Exited"].min(), 2
    )

    stronger_driver = (
        "Activity Status" if activity_swing > product_swing else "Product Count"
    )

    # =========================================================
    # DYNAMIC DECOMPOSITION FINDING BLOCK
    # =========================================================

    # ── Recalculate both swings from current filtered data ──
    product_swing = round(
        product_threshold["Exited"].max() - product_threshold["Exited"].min(), 2
    )

    activity_swing = (
        round(
            activity_threshold["Exited"].max() - activity_threshold["Exited"].min(), 2
        )
        if len(activity_threshold) > 1
        else 0
    )

    # ── Determine stronger driver ──
    if activity_swing > product_swing:
        stronger_driver = "Activity Status"
        weaker_driver = "Product Count"
        stronger_swing = activity_swing
        weaker_swing = product_swing
        stronger_icon = "🏃"
        action_sentence = (
            "Re-engagement campaigns (activating inactive customers) "
            "will deliver more churn reduction per customer than "
            "product cross-selling alone."
        )
    else:
        stronger_driver = "Product Count"
        weaker_driver = "Activity Status"
        stronger_swing = product_swing
        weaker_swing = activity_swing
        stronger_icon = "📦"
        action_sentence = (
            "Cross-sell campaigns (adding a second product) "
            "will deliver more churn reduction per customer than "
            "re-engagement efforts alone."
        )

    # ── How dominant is the stronger driver? ──
    driver_ratio = round(stronger_swing / weaker_swing, 1) if weaker_swing > 0 else 0

    if driver_ratio >= 2.0:
        dominance_word = "strongly dominates"
        confidence_word = "with high confidence"
    elif driver_ratio >= 1.3:
        dominance_word = "is meaningfully stronger than"
        confidence_word = "with moderate confidence"
    else:
        dominance_word = "is marginally stronger than"
        confidence_word = "though both factors are nearly equally important"

    # ── Swing magnitude classification ──
    if stronger_swing >= 30:
        magnitude_word = "very large"
    elif stronger_swing >= 20:
        magnitude_word = "large"
    elif stronger_swing >= 10:
        magnitude_word = "meaningful"
    else:
        magnitude_word = "modest"

    # ── Pre-format all values into safe strings ──
    product_swing_str = f"{product_swing:.2f}"
    activity_swing_str = f"{activity_swing:.2f}"
    stronger_swing_str = f"{stronger_swing:.2f}"
    weaker_swing_str = f"{weaker_swing:.2f}"
    ratio_str = f"{driver_ratio:.1f}"

    # ── Build each paragraph separately ──
    swing_block = (
        f"📊 <strong>Product Count swing:</strong> "
        f"<strong>{product_swing_str} percentage points</strong> "
        f"(churn range across all product tiers)<br>"
        f"📊 <strong>Activity Status swing:</strong> "
        f"<strong>{activity_swing_str} percentage points</strong> "
        f"(churn range between active and inactive customers)<br><br>"
    )

    driver_block = (
        f"🎯 <strong>Stronger Individual Driver: "
        f"{stronger_icon} {stronger_driver}</strong> — "
        f"{stronger_driver} {dominance_word} {weaker_driver} "
        f"{confidence_word}. "
        f"The swing difference is <strong>{magnitude_word}</strong> "
        f"({stronger_swing_str} pts vs {weaker_swing_str} pts — "
        f"a ratio of <strong>{ratio_str}×</strong>).<br><br>"
    )

    action_block = (
        f"💡 <strong>Priority Recommendation:</strong> "
        f"{action_sentence}<br>"
        f"This does not mean {weaker_driver} should be ignored — "
        f"the combined effect (heatmap above) shows the strongest "
        f"retention comes from improving <strong>both</strong> simultaneously."
    )

    # ── Assemble the full finding box ──
    decomp_finding_html = (
        '<div class="finding-box">'
        '<div class="finding-title">📋 Decomposition Findings</div>'
        + swing_block
        + driver_block
        + action_block
        + "</div>"
    )

    st.markdown(decomp_finding_html, unsafe_allow_html=True)

    # ── Threshold Summary Table ──
    # st.markdown("### 📋 Engagement Threshold Summary")
    chart_title("Engagement Threshold Summary")
    threshold_summary = segment_threshold.sort_values("ChurnRate").copy()
    threshold_summary["Risk Level"] = threshold_summary["ChurnRate"].apply(
        lambda x: (
            "🟢 Low Risk" if x < 15 else "🟡 Medium Risk" if x < 30 else "🔴 High Risk"
        )
    )
    threshold_summary["Retention Rate"] = (100 - threshold_summary["ChurnRate"]).round(
        2
    )

    threshold_summary["ChurnRate"] = (threshold_summary["ChurnRate"]).round(2)

    # =========================================================
    # ENGAGEMENT THRESHOLD SUMMARY TABLE — PROPERLY FORMATTED
    # =========================================================

    # ── Prepare display copy (don't modify original threshold_summary) ──
    threshold_table = threshold_summary[
        [
            "ThresholdSegment",
            "ChurnRate",
            "Retention Rate",
            "CustomerCount",
            "Risk Level",
        ]
    ].copy()

    # ── Clean numeric columns — strip any existing '%' text if present ──
    if threshold_table["ChurnRate"].dtype == object:
        threshold_table["ChurnRate"] = (
            threshold_table["ChurnRate"].astype(str).str.replace("%", "").astype(float)
        )

    if threshold_table["Retention Rate"].dtype == object:
        threshold_table["Retention Rate"] = (
            threshold_table["Retention Rate"]
            .astype(str)
            .str.replace("%", "")
            .astype(float)
        )

    threshold_table["ChurnRate"] = threshold_table["ChurnRate"].round(2)
    threshold_table["Retention Rate"] = threshold_table["Retention Rate"].round(2)

    # ── Rename columns for professional display ──
    threshold_table = threshold_table.rename(
        columns={
            "ThresholdSegment": "Customer Segment",
            "ChurnRate": "Churn Rate (%)",
            "Retention Rate": "Retention Rate (%)",
            "CustomerCount": "Customer Count",
        }
    )

    # ── Sort by churn rate descending — highest risk segments shown first ──
    threshold_table = threshold_table.sort_values(
        "Churn Rate (%)", ascending=False
    ).reset_index(drop=True)

    # ── Display with hidden index + proper formatting ──
    # st.markdown('<div class="chart-card">', unsafe_allow_html=True)

    st.dataframe(
        threshold_table,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Customer Segment": st.column_config.TextColumn(
                "Customer Segment", width="medium"
            ),
            "Churn Rate (%)": st.column_config.NumberColumn(
                "Churn Rate (%)", format="%.2f%%"
            ),
            "Retention Rate (%)": st.column_config.NumberColumn(
                "Retention Rate (%)", format="%.2f%%"
            ),
            "Customer Count": st.column_config.NumberColumn(
                "Customer Count", format="%d"
            ),
            "Risk Level": st.column_config.TextColumn("Risk Level", width="small"),
        },
    )

    st.markdown("</div>", unsafe_allow_html=True)

    # ── Finding Box ──
    best_seg = segment_threshold.loc[segment_threshold["ChurnRate"].idxmin()]
    worst_seg = segment_threshold.loc[segment_threshold["ChurnRate"].idxmax()]

    # =========================================================
    # DYNAMIC ENGAGEMENT THRESHOLD FINDING
    # =========================================================

    # ── Best and worst segments ──
    best_seg = segment_threshold.loc[segment_threshold["ChurnRate"].idxmin()]
    worst_seg = segment_threshold.loc[segment_threshold["ChurnRate"].idxmax()]

    # ── Calculate threshold jump: Active|1 → Active|2 products ──
    active_1 = safe_get_value(
        segment_threshold, "ThresholdSegment", "Active | 1 Product(s)", "ChurnRate"
    )
    active_2 = safe_get_value(
        segment_threshold, "ThresholdSegment", "Active | 2 Product(s)", "ChurnRate"
    )

    if active_1 is not None and active_2 is not None:
        threshold_jump = round(active_1 - active_2, 2)
        has_threshold = True
    else:
        threshold_jump = None
        has_threshold = False

    # ── Danger zone: Inactive + high product count ──
    inactive_3 = safe_get_value(
        segment_threshold, "ThresholdSegment", "Inactive | 3 Product(s)", "ChurnRate"
    )
    inactive_4 = safe_get_value(
        segment_threshold, "ThresholdSegment", "Inactive | 4 Product(s)", "ChurnRate"
    )

    danger_rates = [r for r in [inactive_3, inactive_4] if r is not None]
    danger_exists = len(danger_rates) > 0
    danger_avg = round(sum(danger_rates) / len(danger_rates), 1) if danger_exists else 0

    # ── Overall risk spread across all segments ──
    churn_spread = round(
        segment_threshold["ChurnRate"].max() - segment_threshold["ChurnRate"].min(), 2
    )

    # ── Threshold sharpness word ──
    if has_threshold and threshold_jump is not None:
        if threshold_jump >= 20:
            sharpness_word = "extremely sharp"
            action_urgency = (
                "This is the single highest-ROI retention action available."
            )
        elif threshold_jump >= 10:
            sharpness_word = "significant"
            action_urgency = (
                "Cross-selling a second product should be a priority initiative."
            )
        else:
            sharpness_word = "moderate"
            action_urgency = (
                "Product cross-sell shows positive but limited retention impact."
            )
    else:
        sharpness_word = None
        action_urgency = None

    # ── Danger zone sentence (only if data exists) ──
    if danger_exists:
        if danger_avg >= 70:
            danger_word = "extreme"
            danger_explanation = (
                "These customers have been over-sold products "
                "without genuine engagement — a critical signal of "
                "imminent high-value churn."
            )
        elif danger_avg >= 40:
            danger_word = "high"
            danger_explanation = (
                "Product depth alone does not protect retention "
                "without active engagement."
            )
        else:
            danger_word = "elevated"
            danger_explanation = "Monitor this segment for further deterioration."
    else:
        danger_word = None
        danger_explanation = None

    # ── Pre-format all values into safe strings ──
    best_seg_name = best_seg["ThresholdSegment"]
    best_churn_str = f"{best_seg['ChurnRate']:.2f}"
    worst_seg_name = worst_seg["ThresholdSegment"]
    worst_churn_str = f"{worst_seg['ChurnRate']:.2f}"
    churn_spread_str = f"{churn_spread:.2f}"
    threshold_jump_str = (
        f"{threshold_jump:.2f}" if threshold_jump is not None else "N/A"
    )
    danger_avg_str = f"{danger_avg:.1f}" if danger_exists else "N/A"

    # ── Build each sentence block separately ──
    segment_block = (
        "🟢 <strong>Safest Segment:</strong> "
        f"<strong>{best_seg_name}</strong> — "
        f"Churn Rate: <strong>{best_churn_str}%</strong><br>"
        "🔴 <strong>Highest Risk Segment:</strong> "
        f"<strong>{worst_seg_name}</strong> — "
        f"Churn Rate: <strong>{worst_churn_str}%</strong><br>"
        f"📊 <strong>Overall Risk Spread:</strong> "
        f"<strong>{churn_spread_str} percentage points</strong> "
        f"across all engagement-product combinations.<br><br>"
    )

    if has_threshold and sharpness_word:
        threshold_block = (
            f"📌 <strong>Critical Threshold Identified:</strong> "
            f"Moving an Active customer from 1 → 2 products "
            f"delivers a <strong>{sharpness_word}</strong> churn reduction of "
            f"<strong>{threshold_jump_str} percentage points</strong> "
            f"({active_1:.1f}% → {active_2:.1f}%). "
            f"{action_urgency}<br><br>"
        )
    else:
        threshold_block = (
            "📌 <strong>Threshold Note:</strong> "
            "The 1→2 product threshold comparison is unavailable "
            "under the current filter selection.<br><br>"
        )

    if danger_exists and danger_word:
        danger_block = (
            f"⚠ <strong>Danger Zone Detected:</strong> "
            f"Inactive customers with 3–4 products show "
            f"<strong>{danger_word}</strong> churn "
            f"(averaging <strong>{danger_avg_str}%</strong>). "
            f"{danger_explanation}<br>"
        )
    else:
        danger_block = (
            "⚠ <strong>Danger Zone:</strong> "
            "Inactive high-product customers not present "
            "in current filter selection.<br>"
        )

    # ── Assemble full finding box ──
    finding_html = (
        '<div class="finding-box">'
        '<div class="finding-title">'
        "📋 Engagement Threshold Findings"
        "</div>" + segment_block + threshold_block + danger_block + "</div>"
    )

    st.markdown(finding_html, unsafe_allow_html=True)
    # =========================================================
    # FOOTER — ALWAYS VISIBLE
    # =========================================================

st.markdown("### 📋 Key Findings")

# Key Findings — Engagement Analysis
# calculation here for whole dataset for this key findings
engagement_analysis_global = (
    df.groupby("EngagementProfile")
    .agg(
        ChurnRate=("Exited", lambda x: x.mean() * 100),
        CustomerCount=("Exited", "count"),
    )
    .reset_index()
)

best_profile_k = engagement_analysis_global.loc[
    engagement_analysis_global["ChurnRate"].idxmin()
]

worst_profile_k = engagement_analysis_global.loc[
    engagement_analysis_global["ChurnRate"].idxmax()
]

st.markdown(
    f"""
    <div class="finding-box">
        <div class="finding-title">📋 Key Findings — Engagement Analysis</div>
        ✅ Lowest churn: <strong>{best_profile_k['EngagementProfile']}</strong>
        — <strong>{best_profile_k['ChurnRate']:.2f}%</strong><br>
        ⚠ Highest churn: <strong>{worst_profile_k['EngagementProfile']}</strong>
        — <strong>{worst_profile_k['ChurnRate']:.2f}%</strong><br>
        📈 Customer engagement strongly influences retention.
    </div>
    """,
    unsafe_allow_html=True,
)

# Key Findings — Product Utilization
# calculation for this part only here whole dataset considered
product_analysis_all = (
    df.groupby("NumOfProducts")
    .agg(
        ChurnRate=("Exited", lambda x: x.mean() * 100),
        CustomerCount=("Exited", "count"),
    )
    .reset_index()
)

best_product_k = product_analysis_all.loc[product_analysis_all["ChurnRate"].idxmin()]

worst_product_k = product_analysis_all.loc[product_analysis_all["ChurnRate"].idxmax()]

st.markdown(
    f"""
    <div class="finding-box">
        <div class="finding-title">📋 Key Findings — Product Utilization</div>
        ✅ Lowest churn: <strong>{int(best_product_k['NumOfProducts'])} products</strong>
        — <strong>{best_product_k['ChurnRate']:.2f}%</strong><br>
        ⚠ Highest churn: <strong>{int(worst_product_k['NumOfProducts'])} products</strong>
        — <strong>{worst_product_k['ChurnRate']:.2f}%</strong><br>
        📈 Product adoption significantly impacts customer loyalty.
    </div>
    """,
    unsafe_allow_html=True,
)


# Key Findings — Premium Customer Risk

# calculation here for this key finding only, here whole dataset considered.

at_risk_customers_all = df[(df["Balance"] > high_balance) & (df["IsActiveMember"] == 0)]


premium_count_k = len(at_risk_customers_all)

premium_percent_k = round(premium_count / len(df) * 100, 2)
st.markdown(
    f"""
    <div class="finding-box">
        <div class="finding-title">📋 Key Findings — Premium Customer Risk</div>
        ⚠ <strong>{premium_count_k}</strong> high-balance inactive customers identified.<br>
        📊 They represent <strong>{premium_percent_k}%</strong> of the customer base.<br>
        💰 Targeted retention campaigns are strongly recommended.
    </div>
    """,
    unsafe_allow_html=True,
)

# Key Findings — Relationship Strength

# Calculation here for this key finding only, here whole dataset considered.
relationship_analysis_all = (
    df.groupby("RelationshipStrengthIndex")
    .agg(
        ChurnRate=("Exited", lambda x: x.mean() * 100),
        CustomerCount=("Exited", "count"),
    )
    .reset_index()
)

best_relationship_k = relationship_analysis_all.loc[
    relationship_analysis_all["ChurnRate"].idxmin()
]

worst_relationship_k = relationship_analysis_all.loc[
    relationship_analysis_all["ChurnRate"].idxmax()
]
st.markdown(
    f"""
    <div class="finding-box">
        <div class="finding-title">📋 Key Findings — Relationship Strength</div>
        ✅ Score <strong>{int(best_relationship_k['RelationshipStrengthIndex'])}</strong>
        → Lowest churn: <strong>{best_relationship_k['ChurnRate']:.2f}%</strong><br>
        ⚠ Score <strong>{int(worst_relationship_k['RelationshipStrengthIndex'])}</strong>
        → Highest churn: <strong>{worst_relationship_k['ChurnRate']:.2f}%</strong><br>
        📈 Stronger relationships associate with significantly better retention.
    </div>
    """,
    unsafe_allow_html=True,
)

# summary


st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

# ── EXECUTIVE SUMMARY  ──


st.markdown(
    f"""
    <div class="exec-card">
        <h3>📊 Executive Summary</h3>
        <div class="exec-row">📋 Total Customers Analyzed: <strong>{len(filtered_df):,}</strong></div>
        <div class="exec-row">📉 Overall Churn Rate: <strong>{overall_churn}%</strong></div>
        <div class="exec-row">📈 Overall Retention Rate: <strong>{overall_retention}%</strong></div>
        <div class="exec-row">🔴 Highest Risk Segment: <strong>{worst_profile_exec['EngagementProfile']}</strong></div>
        <div class="exec-row">🟢 Most Loyal Segment: <strong>{best_profile_exec['EngagementProfile']}</strong></div>
        <div class="exec-row">⚠ At-Risk Premium Customers: <strong>{premium_count}</strong></div>
        <div class="exec-strategy">
            💡 <strong style="color:#FFFFFF;">Recommended Strategy:</strong>
            Improve customer engagement, increase product adoption,
            and focus on retaining high-value inactive customers.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

# ── Business Insights ──


st.markdown("---")

st.markdown(
    "Developed by Sanjoy Das | Data Analyst Internship Project | European Central Bank (ECB)"
)

st.markdown(
    """
<div class="dash-footer">
    <strong>Sanjoy Das</strong> · BE Electrical, Jadavpur University · Certified Energy Auditor (BEE) ·
    Data Analyst Internship Project · <strong>Unified Mentor Pvt Ltd</strong>
    &nbsp;|&nbsp;
    <strong>European Central Bank (ECB)</strong> · Customer Retention Analytics Dashboard ·
    <a href="https://www.ecb.europa.eu" target="_blank"
       style="color:#003299; text-decoration:none;">ecb.europa.eu</a>
</div>
""",
    unsafe_allow_html=True,
)
