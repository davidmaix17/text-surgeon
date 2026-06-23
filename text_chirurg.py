import streamlit as st

st.set_page_config(page_title="Text Surgeon | Online Text Tools", layout="centered")

st.title("✂️ Text Surgeon: Fast Online Text Tools")
st.write("Clean, format, and optimize your text instantly.")

# Vstupní pole
text = st.text_area("Paste your text here:", height=200)

col1, col2, col3 = st.columns(3)

# Logika nástroje
if text:
    if col1.button("Uppercase"):
        st.write("### Result:")
        st.code(text.upper())
    
    if col2.button("Remove Duplicates"):
        st.write("### Result:")
        lines = text.splitlines()
        unique_lines = list(dict.fromkeys(lines))
        st.code("\n".join(unique_lines))
        
    if col3.button("Remove Special Chars"):
        st.write("### Result:")
        clean_text = "".join(c for c in text if c.isalnum() or c.isspace())
        st.code(clean_text) Text Surgeon: Fast Online Text Tools!
        
