import streamlit as st
from googletrans import Translator, LANGUAGES
from gtts import gTTS

# Initialize translator
translator = Translator()

# Streamlit Page Config
st.set_page_config(page_title="🌐 Language Translator", page_icon="🔠", layout="wide")

# --- Title ---
st.markdown("<h1 style='text-align:center; color:#2c3e50;'>🌍 Language Translation Tool</h1>", unsafe_allow_html=True)
st.write("Translate text between **Indian & Global languages** easily.")

# --- Input text ---
text_input = st.text_area("✍️ Enter text:", height=120)

# --- Indian Languages (manual list for better control) ---
indian_languages = {
    "Hindi": "hi",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "Bengali": "bn",
    "Odia": "or",
    "Tamil": "ta",
    "Telugu": "te",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Urdu": "ur",
    "Konkani": "gom",
    "Sanskrit": "sa",
    "Assamese": "as",
    "Kashmiri": "ks",
    "Manipuri": "mni",
    "Sindhi": "sd"
}

# --- Merge Indian + Global Languages ---
global_languages = {name.title(): code for code, name in LANGUAGES.items()}
all_languages = {**indian_languages, **global_languages}

# --- Language selectors ---
col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("🌎 Source Language", list(all_languages.keys()), index=list(all_languages.keys()).index("English"))
with col2:
    target_lang = st.selectbox("🎯 Target Language", list(all_languages.keys()), index=list(all_languages.keys()).index("Hindi"))

# Get language codes
src_code = all_languages[source_lang]
tgt_code = all_languages[target_lang]

# --- Translate ---
if st.button("🚀 Translate"):
    if text_input.strip():
        try:
            translation = translator.translate(text_input, src=src_code, dest=tgt_code)
            translated_text = translation.text

            st.success("✅ Translation Successful!")
            st.text_area("📝 Translated Text:", value=translated_text, height=120)

            # --- Text-to-Speech Option ---
            if st.checkbox("🔊 Play Translation Audio"):
                try:
                    tts = gTTS(translated_text, lang=tgt_code)
                    tts.save("translated_audio.mp3")
                    st.audio("translated_audio.mp3")
                except:
                    st.warning("⚠️ Audio not available for this language.")
        except Exception as e:
            st.error(f"❌ Error: {e}")
    else:
        st.warning("⚠️ Please enter some text to translate.")
