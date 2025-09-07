from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from PIL import Image
import os
import google.generativeai as genai
from io import BytesIO

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.0-flash-exp-image-generation")

def generate_response(input_text, image_data, prompt):
    response = model.generate_content([input_text, image_data[0], prompt])
    return response.text

def input_image_details(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.read()
    if not bytes_data:
        st.error("Uploaded file is empty.")
    else:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image.", use_column_width=True)

        image_parts = [{
            "inline_data": {
                "mime_type": uploaded_file.type,
                "data": bytes_data
            }
        }]

st.set_page_config(page_title="MultiLanguage Image Extractor")
st.header("MultiLanguage Image Extractor")
input=st.text_input("Input Prompt: ",key="input")
uploaded_file=st.file_uploader("Choose an image...",type=["jpg","jpeg","png","webp"])
image=""

input_prompt="""
You are an expert at understanding invoices. We will upload an image of an invoice and you will have to answer any question based on the uploaded image of invoice.
"""

if uploaded_file is not None:
    bytes_data = uploaded_file.read()
    if not bytes_data:
        st.error("Uploaded file is empty.")
    else:
        # Use BytesIO to reset the stream for PIL and Gemini
        image_stream = BytesIO(bytes_data)
        image = Image.open(image_stream)
        st.image(image, caption="Uploaded Image", use_column_width=True)

        image_data = [{
            "inline_data": {
                "mime_type": uploaded_file.type,
                "data": bytes_data
            }
        }]
        submit=st.button("Tell me about the Invoice")
        if submit:
            try:
                response = generate_response(input, image_data, input_prompt)
                st.subheader("The response is:")
                st.write(response)
            except Exception as e:
                st.error(f"Error: {e}")



