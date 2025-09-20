import streamlit as st
import requests

st.title("MediTrust")

age = st.number_input("Enter patient age", min_value=0)
drug = st.text_input("Enter drug name")

if st.button("Get Recommendation"):
    response = requests.post("http://localhost:8000/recommend", json={"age": age, "drug_name": drug})
    st.write(response.json()["dosage"])
from transformers import AutoTokenizer, AutoModelForCausalLM

tokenizer = AutoTokenizer.from_pretrained("ibm-granite/granite-3.2-8b-instruct")
model = AutoModelForCausalLM.from_pretrained("ibm-granite/granite-3.2-8b-instruct")

def get_dosage_recommendation(age, drug_name):
    prompt = f"What is the recommended dosage for {drug_name} for a patient aged {age}?"
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=100)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)
