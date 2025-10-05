import streamlit as st
import google.generativeai as genai

# Configure Gemini with API key
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

gpt_model = "gemini-2.0-flash"
pre_prompt = "Teach me the following concept:"
response = ""

st.title("ProfessorGPT App")
st.divider()
prompt = st.text_input("What do you want to learn?")
gpt_button = st.button("Teach me")
st.caption("ProfessorGPT will work when you press the button.")
st.divider()

if gpt_button and prompt.strip():
    with st.spinner("I am preparing your lecture..."):
        model = genai.GenerativeModel(gpt_model)
        response = model.generate_content(pre_prompt + " " + prompt)
    st.snow()
    st.write(response.text)
