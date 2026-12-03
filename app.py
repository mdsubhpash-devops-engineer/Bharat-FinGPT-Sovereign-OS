import streamlit as st
import datetime
import os

st.set_page_config(page_title="Bharat FinGPT - Sovereign OS", page_icon="🇮🇳", layout="wide", initial_sidebar_state="collapsed")

# --- RBI OFFICIAL + ALL GOLDEN RULES FIXED ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800;900&family=Noto+Serif:wght@400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Noto Serif', Georgia, serif !important; }
h1, h2, h3 { font-family: 'Playfair Display', Georgia, serif !important; font-weight: 800 !important; color: #0A2A5E !important; letter-spacing: 0.5px !important; text-transform: uppercase; }
.stApp { background-color: #FFFFFF !important; }
.tricolor-bar { height: 8px; background: linear-gradient(to right, #FF9933 33%, #FFFFFF 33%, #FFFFFF 66%, #138808 66%); border-bottom: 1px solid #ddd; margin: -60px -60px 20px -60px; }
.official-header { background: #0A2A5E; color: white !important; padding: 12px 20px; border-radius: 6px; text-align: center; font-family: 'Noto Serif', serif; font-weight: 700; letter-spacing: 1px; margin-bottom: 20px; }
.official-header span { color: #FFD700; }
input, textarea, select, [data-baseweb="select"] { background-color: #FFFFFF !important; color: #000000 !important; border: 1px solid #0A2A5E !important; }
div[data-baseweb="select"] > div { background-color: #FFFFFF !important; color: #000000 !important; }
/* ASK BUTTON - WHITE TEXT - NEVER BLACK AGAIN */
.stButton > button { background-color: #0A2A5E !important; color: white !important; font-family: 'Noto Serif', serif !important; font-weight: 700 !important; letter-spacing: 1px !important; border-radius: 4px !important; padding: 8px 30px !important; }
.stButton > button p, .stButton > button div, .stButton > button span { color: white !important; }
.stTabs [data-baseweb="tab"] { font-family: 'Noto Serif', serif !important; font-weight: 700 !important; color: #0A2A5E !important; font-size: 16px !important; }
div[data-testid="stMetric"] { background: #F8F9FA; border: 1px solid #0A2A5E; border-left: 5px solid #FF9933; padding: 15px; border-radius: 6px; }
.demo-badge { background: #FFF3CD; border: 1px solid #FF9933; padding: 8px 12px; border-radius: 4px; text-align: center; font-weight: 700; color: #000000 !important; margin-bottom: 15px; }
</style>
<div class="tricolor-bar"></div>
<div class="official-header">GOVERNMENT OF INDIA • <span>BHARAT FINGPT</span> • SOVEREIGN OS • DATA IN INDIA | DECISION IN INDIA</div>
<div class="demo-badge">⚠️ DEMO DATA ONLY - For Demonstration Purpose - Not Real Bank Data</div>
""", unsafe_allow_html=True)

if os.path.exists("logo.png"):
    st.image("logo.png", width=130)
else:
    st.markdown("### 🇮🇳 Bharat FinGPT")
st.title("🇮🇳 Bharat FinGPT - Sovereign OS")
st.caption("Data in India | Decision in India | Vijayawada DC | © 2026 Subhan Pasha")

farmers = {
    "9000123456": {"name": "Ramesh", "loan": 50000, "emi": 4200, "status": "Approved"},
    "9000654321": {"name": "Sita", "loan": 80000, "emi": 6800, "status": "Pending"},
}

if "audit" not in st.session_state:
    st.session_state.audit = []

tab1, tab2, tab3 = st.tabs(["Voice Copilot", "Fraud + Audit", "Cost Dashboard"])

with tab1:
    phone = st.text_input("Farmer Phone:", value="9000123456")
    q = st.selectbox("Question:", ["Loan Status?", "EMI Amount?"])
    if st.button("ASK"):
        f = farmers.get(phone)
        if f:
            ans = f"Hello {f['name']}, Your loan is {f['status']}. Amount Rs.{f['loan']}, EMI Rs.{f['emi']}."
            st.success(ans)
            st.session_state.audit.append(f"{datetime.datetime.now()} | {phone} | {q}")
        else:
            st.error("Farmer not found")

with tab2:
    st.write("Duplicate Check: No Duplicate Found")
    st.write("Audit Log:")
    for log in st.session_state.audit:
        st.write(log)

with tab3:
    c1, c2, c3 = st.columns(3)
    c1.metric("US Server / Year", "$2000")
    c2.metric("Bharat FinGPT / Year", "$12")
    c3.metric("Saved", "99.4%")
    st.write("50,000 Transactions -> 0 Dollar Difference | 5 Days -> 4 Hours")

st.markdown("---")
st.caption("Copyright (c) 2026 Subhan Pasha | Bharat FinGPT™ | All Rights Reserved | Demo Data Only")
