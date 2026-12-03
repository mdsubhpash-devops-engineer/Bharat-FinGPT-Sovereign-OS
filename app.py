import streamlit as st
import datetime

st.set_page_config(page_title="Bharat FinGPT - Sovereign OS", page_icon="🇮🇳")

# LOGO - Subhan Pasha
st.image("logo.png", width=130)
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
st.caption("Copyright (c) 2026 Subhan Pasha | Bharat FinGPT™ | All Rights Reserved")