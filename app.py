import streamlit as st
from googletrans import Translator

st.set_page_config(page_title="English → Nepali Translator", layout="wide")
st.title("🇬🇧 English → 🇳🇵 Nepali Translator")
st.write("Enter English text below and get the Nepali translation instantly.")

translator = Translator()

# Input text
english_text = st.text_area("Enter English text:", "")

# Translate button
if st.button("Translate"):
    if english_text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        translation = translator.translate(english_text, src="en", dest="ne")
        st.success("✅ Translation Completed!")
        st.subheader("Nepali Translation:")
        st.write(translation.text)
