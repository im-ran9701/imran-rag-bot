import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader

st.set_page_config(page_title="Immu RAG Bot", page_icon="📄")
st.markdown("<h1 style='text-align:center;'>📄 Immu RAG Bot</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Apni PDF daalo, usi se sawal pucho!</p>", unsafe_allow_html=True)

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except:
    api_key = st.sidebar.text_input("API Key daalo", type="password")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-flash-latest")

    # 1. PDF Upload
    pdf_file = st.file_uploader("Apni PDF yaha daalo", type="pdf")

    if pdf_file:
        # PDF ka text nikalna
        reader = PdfReader(pdf_file)
        pdf_text = ""
        for page in reader.pages:
            pdf_text += page.extract_text()

        st.success(f"Ho gaya! {len(reader.pages)} page padh liye maine!")

        # 2. Sawal puchna
        question = st.chat_input("PDF se kuch pucho...")

        if question:
            # Yehi RAG hai - PDF + Sawal dono AI ko bheja
            prompt = f"""
            Neeche di gayi PDF ke text se hi jawab do.
            Agar jawab PDF me nahi hai to bol do 'Ye PDF me nahi hai'.

            PDF Text:
            {pdf_text[:10000]}

            Sawal: {question}
            """
            with st.spinner("PDF me dhoond raha hu..."):
                response = model.generate_content(prompt)
                st.markdown(response.text)
    else:
        st.info("Pehle upar se ek PDF upload karo bhai!")
else:
    st.warning("Pehle Secrets me API Key daalo!")
