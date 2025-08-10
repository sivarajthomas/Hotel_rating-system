import streamlit as st
import pandas as pd
import joblib
import gspread
import qrcode
from io import BytesIO
from oauth2client.service_account import ServiceAccountCredentials
import matplotlib.pyplot as plt


scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name(r"creds.json", scope)
client = gspread.authorize(creds)
sheet = client.open_by_key("1CxNjuBwVEIDYwquNYyIsAC_tR8Nl6imHN1hM2DKSOts").sheet1

model = joblib.load(r"hotel_rating_model.pkl")

st.set_page_config(page_title="Hotel Feedback System", layout="centered")


if 'page' not in st.session_state:
    st.session_state.page = 'home'

if st.session_state.page == 'home':
    st.title("📲 Customer Feedback Collection")

    form_url = "https://docs.google.com/forms/d/e/1FAIpQLScReLS6LYs0davl7Ajpe_Rbc04ps-IKsZQP-LKFVOILfi_2QA/viewform?usp=dialog" 

    st.subheader("Scan to Give Feedback")
    qr = qrcode.make(form_url)
    buf = BytesIO()
    qr.save(buf)
    st.image(buf.getvalue(), width=200)

    st.write("Or [click here to open the form](%s)" % form_url)

    if st.button("Manager: Calculate Rating & View Dashboard"):
        st.session_state.page = 'dashboard'
        st.rerun()



elif st.session_state.page == 'dashboard':
    st.title("🏨 Hotel Rating Dashboard")

 
    data = pd.DataFrame(sheet.get_all_records())
    features = ['FOOD TASTE (1-5)', 'HYGIENE (1-5)', 'AMBIANCE (1-5)', 'SERVICE (1-5)', 'PRICE (1-5)']
    df = data[features].apply(pd.to_numeric, errors='coerce').dropna()

 
    input_row = df.mean().to_frame().T
    prediction = model.predict(input_row)[0]

   
    st.subheader("⭐ Predicted Hotel Rating")
    st.markdown(f"<h1 style='text-align: center; font-size: 48px;'>⭐ {prediction:.2f} / 5</h1>", unsafe_allow_html=True)

   
    st.subheader("📊 Attribute Scores")
    st.bar_chart(df.mean())

    
    fig, ax = plt.subplots()
    ax.pie(df.mean(), labels=df.columns, autopct='%1.1f%%')
    st.pyplot(fig)

   
    weakest = df.mean().idxmin()
    st.subheader("💡 Suggested Area for Improvement")
    st.warning(f"Improve: {weakest}")

   
    if 'SHARE YOUR VALUABLE COMMENTS' in data.columns:
        st.subheader("💬 Customer Comments")
        for comment in data['SHARE YOUR VALUABLE COMMENTS']:
            if comment.strip():
                st.info(f""""{comment}""")

    if st.button("🔙 Go Back to Home"):
        st.session_state.page = 'home'
        st.rerun()

