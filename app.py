import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="English → Nepali Translator", layout="wide")
st.title("🇬🇧 English → 🇳🇵 Nepali Translator")
st.write("Enter English text below and get Nepali translation instantly.")

# Input
english_text = st.text_area("Enter English text:")

# Translate button
if st.button("Translate"):
    if english_text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        translation = GoogleTranslator(source='en', target='ne').translate(english_text)
        st.subheader("Nepali Translation:")
        st.success(translation)
