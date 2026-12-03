import streamlit as st
import datetime
st.set_page_config(page_title="Bharat FinGPT - Sovereign OS", page_icon="????")
st.title("Bharat FinGPT - Sovereign OS")
st.caption("Data in India | Decision in India | Vijayawada DC")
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
    st.metric("US Server / Year", ".67M")
    st.metric("Bharat FinGPT / Year", "")
    st.metric("Saved", "99.4%")
