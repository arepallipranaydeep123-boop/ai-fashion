import streamlit as st
from fashion_generator import generate_fashion

st.set_page_config(page_title="AI Fashion Generator")

st.title("👗 AI Fashion Generator")

st.write("Generate fashion outfit ideas using AI")

style = st.selectbox(
    "Choose Style",
    ["Casual", "Formal", "Streetwear", "Party"]
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female", "Unisex"]
)

occasion = st.selectbox(
    "Occasion",
    ["College", "Office", "Wedding", "Travel"]
)

if st.button("Generate Outfit"):
    
    with st.spinner("Generating..."):
        outfit = generate_fashion(
            style,
            gender,
            occasion
        )

    st.success("Outfit Generated!")
    st.write(outfit)