import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="PharmaGuard — Medicine Expiry Risk",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }
html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    background: #F5F6FA !important;
    color: #0F172A !important;
}
#MainMenu { visibility: visible !important; }
footer { visibility: hidden; }
header { visibility: visible !important; }
[data-testid="stHeader"] {
    background: transparent !important;
    height: 3rem !important;
}
[data-testid="stHeader"]::before { display: none !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* SIDEBAR STYLING */
[data-testid="stSidebar"] {
    background: #0F172A !important;
    border-right: 1px solid #1E293B !important;
    min-width: 280px !important;
}
[data-testid="stSidebar"] * { color: #E2E8F0 !important; }
[data-testid="stSidebar"] .stMarkdown p { color: #94A3B8 !important; font-size: 0.85rem !important; }
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: #F8FAFC !important; font-size: 1rem !important; font-weight: 700 !important; }
section[data-testid="stSidebarContent"] { padding: 1.5rem 1.25rem !important; }

/* NAVBAR */
.navbar {
    background: #ffffff;
    border-bottom: 2px solid #E2E8F0;
    padding: 0 2.5rem;
    height: 70px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: sticky;
    top: 3rem;
    z-index: 999;
    box-shadow: 0 2px 20px rgba(0,0,0,0.06);
}
.nav-logo {
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: 1.35rem;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.5px;
}
.nav-logo-icon {
    width: 36px; height: 36px;
    background: linear-gradient(135deg, #4F46E5, #7C3AED);
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
}
.nav-badge {
    background: #EEF2FF;
    color: #4F46E5;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 20px;
    letter-spacing: 1px;
    text-transform: uppercase;
    border: 1px solid #C7D2FE;
}
.nav-right {
    display: flex;
    align-items: center;
    gap: 1.5rem;
    font-size: 0.88rem;
    color: #64748B;
    font-weight: 500;
}
.nav-status {
    display: flex;
    align-items: center;
    gap: 7px;
    font-size: 0.85rem;
    color: #059669;
    font-weight: 600;
    background: #ECFDF5;
    padding: 6px 14px;
    border-radius: 20px;
    border: 1px solid #A7F3D0;
}
.nav-status-dot {
    width: 8px; height: 8px;
    background: #10B981;
    border-radius: 50%;
    animation: pulse 2s infinite;
}
@keyframes pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:0.5;transform:scale(0.85)} }

/* HERO */
.hero {
    background: #ffffff;
    border-bottom: 2px solid #E2E8F0;
    padding: 3.5rem 3rem 3rem;
    position: relative;
    overflow: hidden;
}
.hero::after {
    content: '';
    position: absolute;
    right: -100px; top: -100px;
    width: 500px; height: 500px;
    background: radial-gradient(circle, #4F46E510 0%, transparent 65%);
    pointer-events: none;
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: #EEF2FF;
    border: 1px solid #C7D2FE;
    color: #4F46E5;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 6px 14px;
    border-radius: 20px;
    margin-bottom: 1.25rem;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.hero-title {
    font-size: 3rem;
    font-weight: 800;
    color: #0F172A;
    line-height: 1.15;
    margin-bottom: 1rem;
    letter-spacing: -1.2px;
}
.hero-title .accent { color: #4F46E5; }
.hero-desc {
    font-size: 1.1rem;
    color: #475569;
    font-weight: 400;
    max-width: 580px;
    line-height: 1.7;
    margin-bottom: 2.5rem;
}
.stats-row {
    display: flex;
    gap: 0;
    border: 1.5px solid #E2E8F0;
    border-radius: 14px;
    overflow: hidden;
    width: fit-content;
    background: white;
}
.stat-box {
    padding: 1rem 1.75rem;
    border-right: 1.5px solid #E2E8F0;
    display: flex;
    flex-direction: column;
    gap: 3px;
}
.stat-box:last-child { border-right: none; }
.stat-val {
    font-size: 1.6rem;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.8px;
    line-height: 1;
}
.stat-val .accent { color: #4F46E5; }
.stat-lbl {
    font-size: 0.72rem;
    color: #94A3B8;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}

/* MAIN */
.main-wrap { padding: 2.5rem 3rem; max-width: 1300px; margin: 0 auto; }

/* SECTION HEADERS */
.sec-head {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 1.5rem;
    padding-bottom: 0.75rem;
    border-bottom: 1.5px solid #F1F5F9;
}
.sec-num {
    width: 32px; height: 32px;
    background: #4F46E5;
    color: white;
    border-radius: 9px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.85rem;
    font-weight: 800;
    flex-shrink: 0;
    box-shadow: 0 3px 10px #4F46E540;
}
.sec-name {
    font-size: 1.1rem;
    font-weight: 700;
    color: #0F172A;
    letter-spacing: -0.3px;
}
.sec-sub {
    font-size: 0.83rem;
    color: #94A3B8;
    font-weight: 500;
    margin-left: auto;
}

/* INSIGHT BAR */
.ins-bar {
    background: white;
    border: 1.5px solid #E2E8F0;
    border-radius: 14px;
    padding: 1.25rem 1.75rem;
    margin: 1.75rem 0;
    display: flex;
    align-items: center;
    gap: 0;
    flex-wrap: wrap;
    box-shadow: 0 2px 12px rgba(0,0,0,0.04);
}
.ins-item { display: flex; flex-direction: column; gap: 4px; padding: 0 1.5rem; }
.ins-item:first-child { padding-left: 0; }
.ins-lbl { font-size: 0.7rem; color: #94A3B8; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; }
.ins-val { font-size: 1.1rem; font-weight: 700; color: #0F172A; font-family: 'JetBrains Mono', monospace; }
.ins-div { width: 1.5px; height: 36px; background: #E2E8F0; flex-shrink: 0; }
.ins-badge { padding: 7px 16px; border-radius: 20px; font-size: 0.82rem; font-weight: 700; margin-left: auto; }
.b-safe { background: #DCFCE7; color: #15803D; border: 1px solid #BBF7D0; }
.b-warn { background: #FEF9C3; color: #A16207; border: 1px solid #FDE047; }
.b-risk { background: #FEE2E2; color: #B91C1C; border: 1px solid #FCA5A5; }

/* RESULT */
.res-card {
    border-radius: 18px;
    padding: 2rem;
    margin: 1.75rem 0;
    border: 2px solid;
    position: relative;
    overflow: hidden;
}
.res-card::before { content:''; position:absolute; top:0; left:0; width:5px; height:100%; }
.res-high { background:#FFF5F5; border-color:#FCA5A5; }
.res-high::before { background: linear-gradient(180deg,#EF4444,#DC2626); }
.res-med { background:#FFFBEB; border-color:#FCD34D; }
.res-med::before { background: linear-gradient(180deg,#F59E0B,#D97706); }
.res-low { background:#F0FDF4; border-color:#86EFAC; }
.res-low::before { background: linear-gradient(180deg,#22C55E,#16A34A); }
.res-title { font-size: 1.5rem; font-weight: 800; margin-bottom: 0.5rem; letter-spacing: -0.5px; }
.res-high .res-title { color:#DC2626; }
.res-med .res-title { color:#D97706; }
.res-low .res-title { color:#16A34A; }
.res-sub { font-size: 0.95rem; color: #64748B; margin-bottom: 1.5rem; line-height: 1.6; font-weight: 400; }
.act-label { font-size: 0.73rem; font-weight: 700; color: #94A3B8; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.9rem; }
.act-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 0.85rem; }
.act-item { background: white; border-radius: 12px; padding: 0.9rem 1.1rem; font-size: 0.88rem; color: #334155; border: 1.5px solid #E2E8F0; display: flex; align-items: flex-start; gap: 10px; line-height: 1.5; font-weight: 500; }
.act-dot { width: 7px; height: 7px; border-radius: 50%; flex-shrink:0; margin-top:5px; }
.d-high{background:#EF4444;} .d-med{background:#F59E0B;} .d-low{background:#22C55E;}

/* MODEL STRIP */
.mstrip {
    background: #0F172A;
    border-radius: 14px;
    padding: 1.25rem 1.75rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    margin-top: 1.75rem;
    border: 1px solid #1E293B;
}
.ms-item { display:flex; flex-direction:column; gap:3px; }
.ms-lbl { font-size:0.7rem; color:#475569; text-transform:uppercase; letter-spacing:1px; font-weight:600; }
.ms-val { font-size:0.95rem; font-weight:700; color:#F8FAFC; font-family:'JetBrains Mono',monospace; }
.ms-badge { background:#312E81; border:1px solid #4338CA; color:#A5B4FC; font-size:0.75rem; padding:5px 12px; border-radius:8px; font-weight:600; }

/* BUTTONS */
div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #4F46E5, #7C3AED) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1.75rem !important;
    letter-spacing: -0.1px !important;
    box-shadow: 0 4px 15px #4F46E550 !important;
    transition: all 0.2s ease !important;
}
div[data-testid="stButton"] > button:hover {
    box-shadow: 0 6px 25px #4F46E570 !important;
    transform: translateY(-2px) !important;
}

/* INPUTS */
div[data-testid="stSelectbox"] > div > div {
    border-radius: 12px !important;
    border: 2px solid #E2E8F0 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    background: white !important;
    font-size: 0.92rem !important;
}
div[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: #4F46E5 !important;
    box-shadow: 0 0 0 3px #4F46E520 !important;
}
div[data-testid="stNumberInput"] > div > div > input {
    border-radius: 12px !important;
    border: 2px solid #E2E8F0 !important;
    font-family: 'JetBrains Mono', monospace !important;
    background: white !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
}
div[data-testid="stNumberInput"] > div > div > input:focus {
    border-color: #4F46E5 !important;
    box-shadow: 0 0 0 3px #4F46E520 !important;
}
div[data-testid="stSlider"] > div > div > div { background: #4F46E5 !important; }
label[data-testid="stWidgetLabel"] > div > p {
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    color: #374151 !important;
    letter-spacing: -0.1px !important;
    margin-bottom: 4px !important;
}
div[data-testid="stExpander"] { border: 2px solid #E2E8F0 !important; border-radius: 14px !important; }

/* SIDEBAR CUSTOM */
.sb-logo { display:flex; align-items:center; gap:10px; margin-bottom:1.75rem; padding-bottom:1.25rem; border-bottom:1px solid #1E293B; }
.sb-logo-icon { width:38px; height:38px; background:linear-gradient(135deg,#4F46E5,#7C3AED); border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:1.2rem; flex-shrink:0; }
.sb-logo-text { font-size:1.1rem; font-weight:800; color:#F8FAFC !important; letter-spacing:-0.3px; }
.sb-logo-sub { font-size:0.72rem; color:#475569 !important; font-weight:500; }
.sb-section { margin-bottom:1.5rem; }
.sb-sec-title { font-size:0.7rem; font-weight:700; color:#475569 !important; text-transform:uppercase; letter-spacing:1.2px; margin-bottom:0.85rem; }
.sb-pills { display:flex; flex-wrap:wrap; gap:6px; margin-bottom:1rem; }
.sb-pill { background:#1E293B; border:1px solid #334155; color:#94A3B8 !important; font-size:0.72rem; padding:4px 10px; border-radius:20px; font-weight:500; }
.sb-status { display:flex; align-items:center; gap:8px; background:#0D2137; border:1px solid #1E40AF30; border-radius:10px; padding:0.75rem 1rem; margin-bottom:1.25rem; }
.sb-status-dot-green { width:8px; height:8px; border-radius:50%; background:#10B981; flex-shrink:0; animation:pulse 2s infinite; }
.sb-status-dot-yellow { width:8px; height:8px; border-radius:50%; background:#F59E0B; flex-shrink:0; }
.sb-status-text { font-size:0.83rem; color:#94A3B8 !important; font-weight:500; }
.sb-mlflow { background:#0D1B2A; border:1px solid #1E293B; border-radius:10px; padding:0.85rem 1rem; }
.sb-mlflow-title { font-size:0.72rem; font-weight:700; color:#475569 !important; text-transform:uppercase; letter-spacing:1px; margin-bottom:0.5rem; }
.sb-mlflow-cmd { font-family:'JetBrains Mono',monospace; font-size:0.82rem; background:#0F172A; border:1px solid #1E293B; border-radius:7px; padding:0.5rem 0.75rem; color:#818CF8 !important; margin-bottom:0.4rem; }
.sb-mlflow-sub { font-size:0.75rem; color:#475569 !important; }
.sb-divider { height:1px; background:#1E293B; margin:1.25rem 0; }
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
model_exists = os.path.exists("artifacts/model.pkl") and os.path.exists("artifacts/preprocessor.pkl")
status_dot = "sb-status-dot-green" if model_exists else "sb-status-dot-yellow"
status_text = "Model Ready — XGBoost 98.5%" if model_exists else "No model found — click Train"

with st.sidebar:
    st.markdown(f"""
    <div class="sb-logo">
        <div class="sb-logo-icon">💊</div>
        <div>
            <div class="sb-logo-text">PharmaGuard</div>
            <div class="sb-logo-sub">Medicine Expiry AI</div>
        </div>
    </div>
    <div class="sb-section">
        <div class="sb-sec-title">Model Status</div>
        <div class="sb-status">
            <div class="{status_dot}"></div>
            <div class="sb-status-text">{status_text}</div>
        </div>
    </div>
    <div class="sb-section">
        <div class="sb-sec-title">Models in Pipeline</div>
        <div class="sb-pills">
            <span class="sb-pill">XGBoost</span>
            <span class="sb-pill">Random Forest</span>
            <span class="sb-pill">Gradient Boost</span>
            <span class="sb-pill">Decision Tree</span>
            <span class="sb-pill">Logistic Reg.</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Train / Retrain Model", use_container_width=True):
        with st.spinner("Running MLflow experiments..."):
            try:
                from src.pipeline.train_pipeline import run_training_pipeline
                accuracy, best_model = run_training_pipeline()
                st.success(f"Done! {best_model} — {accuracy:.2%}")
            except Exception as e:
                st.error(f"Failed: {e}")

    st.markdown("""
    <div class="sb-divider"></div>
    <div class="sb-section">
        <div class="sb-sec-title">MLflow Dashboard</div>
        <div class="sb-mlflow">
            <div class="sb-mlflow-title">Run in terminal</div>
            <div class="sb-mlflow-cmd">mlflow ui</div>
            <div class="sb-mlflow-sub">Open: localhost:5000</div>
        </div>
    </div>
    <div class="sb-divider"></div>
    <div style="font-size:0.78rem; color:#334155 !important; line-height:1.7;">
        <div style="font-weight:700;color:#64748B !important;margin-bottom:0.4rem;font-size:0.7rem;text-transform:uppercase;letter-spacing:1px;">About</div>
        Predicts whether a pharmacy medicine will expire before being sold using tabular ML models tracked with MLflow.
    </div>
    """, unsafe_allow_html=True)

# ── NAVBAR ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="navbar">
    <div class="nav-logo">
        <div class="nav-logo-icon">💊</div>
        PharmaGuard
        <span class="nav-badge">ML Powered</span>
    </div>
    <div class="nav-right">
        <div class="nav-status">
            <div class="nav-status-dot"></div>
            System Active
        </div>
        <span style="color:#CBD5E1;font-size:1.1rem;">|</span>
        <span>Medicine Expiry Risk Predictor</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">AI Risk Analysis Platform</div>
    <div class="hero-title">Predict <span class="accent">Expiry Risk</span><br>Before It Costs You</div>
    <div class="hero-desc">
        Enter your pharmacy stock details and our XGBoost model instantly predicts
        whether a medicine is at risk of expiring before being sold — with 98.5% accuracy.
    </div>
    <div class="stats-row">
        <div class="stat-box">
            <div class="stat-val"><span class="accent">98.5</span>%</div>
            <div class="stat-lbl">Model Accuracy</div>
        </div>
        <div class="stat-box">
            <div class="stat-val">5</div>
            <div class="stat-lbl">Models Compared</div>
        </div>
        <div class="stat-box">
            <div class="stat-val">12</div>
            <div class="stat-lbl">Input Features</div>
        </div>
        <div class="stat-box">
            <div class="stat-val">3</div>
            <div class="stat-lbl">Risk Categories</div>
        </div>
        <div class="stat-box">
            <div class="stat-val" style="color:#10B981;">Live</div>
            <div class="stat-lbl">MLflow Tracking</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── CONTENT ───────────────────────────────────────────────────────────────────
if not model_exists:
    st.markdown("""
    <div style="margin:2rem 3rem;background:#FFFBEB;border:2px solid #FCD34D;border-radius:14px;padding:1.25rem 1.5rem;">
        <div style="font-size:1rem;font-weight:700;color:#92400E;margin-bottom:0.3rem;">Model Not Trained Yet</div>
        <div style="font-size:0.88rem;color:#78350F;">Click <b>Train / Retrain Model</b> in the left sidebar to get started.</div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

st.markdown('<div class="main-wrap">', unsafe_allow_html=True)

# SECTION 1
st.markdown("""<div class="sec-head"><div class="sec-num">1</div><div class="sec-name">Medicine Information</div><div class="sec-sub">Core stock details</div></div>""", unsafe_allow_html=True)
c1, c2 = st.columns(2, gap="large")
with c1:
    medicine_type = st.selectbox("Medicine Type", ["Antibiotic","Painkiller","Vitamin","Antacid","Antidiabetic","Antihypertensive","Antifungal","Antipyretic","Supplement","Syrup"])
    stock_quantity = st.number_input("Stock Quantity (units)", min_value=1, max_value=10000, value=100)
with c2:
    daily_sales_rate = st.number_input("Daily Sales Rate (units/day)", min_value=0.1, max_value=500.0, value=5.0, step=0.5)
    price_per_unit = st.number_input("Price Per Unit (Rs.)", min_value=1.0, max_value=5000.0, value=50.0)

# SECTION 2
st.markdown("""<div class="sec-head" style="margin-top:2rem;"><div class="sec-num">2</div><div class="sec-name">Expiry & Stock Timeline</div><div class="sec-sub">Duration & history</div></div>""", unsafe_allow_html=True)
c3, c4 = st.columns(2, gap="large")
with c3:
    days_until_expiry = st.number_input("Days Until Expiry", min_value=1, max_value=1000, value=120)
    months_in_stock = st.number_input("Months Already In Stock", min_value=0, max_value=36, value=2)
with c4:
    reorder_frequency_days = st.number_input("Reorder Frequency (days)", min_value=1, max_value=180, value=30)
    past_expiry_count = st.number_input("Past Expiry Events", min_value=0, max_value=50, value=1)

# SECTION 3
st.markdown("""<div class="sec-head" style="margin-top:2rem;"><div class="sec-num">3</div><div class="sec-name">Storage Environment</div><div class="sec-sub">Shelf life conditions</div></div>""", unsafe_allow_html=True)
c5, c6 = st.columns(2, gap="large")
with c5:
    season = st.selectbox("Current Season", ["Summer","Winter","Monsoon","Spring"])
    storage_condition = st.selectbox("Storage Condition", ["Room Temperature","Refrigerated","Cool & Dry"])
with c6:
    temperature_c = st.slider("Temperature (°C)", min_value=10.0, max_value=45.0, value=28.0)
    humidity_percent = st.slider("Humidity (%)", min_value=20.0, max_value=95.0, value=60.0)

# INSIGHT BAR
days_to_sell = round(stock_quantity / (daily_sales_rate + 0.001), 1)
gap = days_until_expiry - days_to_sell
stock_val = stock_quantity * price_per_unit
sell_ratio = round((days_to_sell / days_until_expiry) * 100, 0) if days_until_expiry > 0 else 0

if gap > 60:
    bc, bt = "b-safe", "Safe Buffer"
elif gap > 0:
    bc, bt = "b-warn", "Watch Closely"
else:
    bc, bt = "b-risk", "At Risk"

st.markdown(f"""
<div class="ins-bar">
    <div class="ins-item"><div class="ins-lbl">Days to Sell</div><div class="ins-val">{days_to_sell}d</div></div>
    <div class="ins-div"></div>
    <div class="ins-item"><div class="ins-lbl">Days Until Expiry</div><div class="ins-val">{days_until_expiry}d</div></div>
    <div class="ins-div"></div>
    <div class="ins-item"><div class="ins-lbl">Buffer Gap</div><div class="ins-val">{gap:.0f}d</div></div>
    <div class="ins-div"></div>
    <div class="ins-item"><div class="ins-lbl">Stock Value</div><div class="ins-val">Rs.{stock_val:,.0f}</div></div>
    <div class="ins-div"></div>
    <div class="ins-item"><div class="ins-lbl">Sell Progress</div><div class="ins-val">{sell_ratio:.0f}%</div></div>
    <div class="ins-div"></div>
    <span class="ins-badge {bc}">{bt}</span>
</div>
""", unsafe_allow_html=True)

# PREDICT
predict_btn = st.button("Run Risk Analysis →", use_container_width=True)

if predict_btn:
    try:
        from src.pipeline.predict_pipeline import CustomData, PredictPipeline
        custom_data = CustomData(
            medicine_type=medicine_type, stock_quantity=stock_quantity,
            daily_sales_rate=daily_sales_rate, days_until_expiry=days_until_expiry,
            reorder_frequency_days=reorder_frequency_days, season=season,
            storage_condition=storage_condition, price_per_unit=price_per_unit,
            temperature_c=temperature_c, humidity_percent=humidity_percent,
            months_in_stock=months_in_stock, past_expiry_count=past_expiry_count,
        )
        df = custom_data.get_data_as_dataframe()
        pipeline = PredictPipeline()
        result = pipeline.predict(df)

        if "High" in result:
            css, title = "res-high", "High Expiry Risk Detected"
            subtitle = "This medicine is very likely to expire before being fully sold. Take immediate action to avoid losses."
            actions = [("d-high","Launch an immediate discount promotion to boost sales velocity"),("d-high","Contact supplier to arrange return of excess stock"),("d-high","Alert your sales team for targeted push-selling campaigns"),("d-high","Cut reorder quantity by 40% in the next procurement cycle")]
        elif "Medium" in result:
            css, title = "res-med", "Medium Risk — Monitor Closely"
            subtitle = "There is a moderate chance this medicine may expire. Take preventive steps to stay safe."
            actions = [("d-med","Review and improve current sales strategy for this item"),("d-med","Offer a small discount or bundle deal to move stock"),("d-med","Double-check storage temperature and humidity levels"),("d-med","Reduce next reorder quantity by 20% as a precaution")]
        else:
            css, title = "res-low", "Low Risk — Stock is Healthy"
            subtitle = "This medicine is well within its sell-by window. No action needed at this time."
            actions = [("d-low","No immediate action required — continue as planned"),("d-low","Maintain your current stock management strategy"),("d-low","Keep reorder frequency and quantities unchanged"),("d-low","Review again as part of your next monthly audit")]

        acts_html = "".join([f'<div class="act-item"><div class="act-dot {d}"></div>{t}</div>' for d, t in actions])
        clean = result.replace('🟢','').replace('🟡','').replace('🔴','').strip()

        st.markdown(f"""
        <div class="res-card {css}">
            <div class="res-title">{title}</div>
            <div class="res-sub">{subtitle}</div>
            <div class="act-label">Recommended Actions</div>
            <div class="act-grid">{acts_html}</div>
        </div>
        <div class="mstrip">
            <div class="ms-item"><div class="ms-lbl">Best Model</div><div class="ms-val">XGBoost</div></div>
            <div class="ms-item"><div class="ms-lbl">Accuracy</div><div class="ms-val">98.50%</div></div>
            <div class="ms-item"><div class="ms-lbl">Experiment Tracker</div><div class="ms-val">MLflow v3</div></div>
            <div class="ms-item"><div class="ms-lbl">Prediction</div><div class="ms-val">{clean}</div></div>
            <div class="ms-item"><div class="ms-lbl">Registry</div><div class="ms-val">v3</div></div>
            <span class="ms-badge">MedicineExpiryRiskPredictor</span>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("View Full Input Data"):
            st.dataframe(df, use_container_width=True)

    except Exception as e:
        st.error(f"Prediction error: {e}")

st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center;padding:2rem 3rem;border-top:2px solid #E2E8F0;margin-top:3rem;
            color:#94A3B8;font-size:0.82rem;font-weight:500;letter-spacing:0.3px;">
    PharmaGuard &nbsp;&nbsp;|&nbsp;&nbsp; XGBoost + MLflow + Streamlit
    &nbsp;&nbsp;|&nbsp;&nbsp; Medicine Expiry Risk Intelligence Platform
</div>
""", unsafe_allow_html=True)