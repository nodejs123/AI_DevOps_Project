import json
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def load_model_config():
    with open("model_config.json", encoding="utf-8") as file:
        return json.load(file)


def load_prompt_config():
    with open("prompt_config.json", encoding="utf-8") as file:
        return json.load(file)


def validate_review(review):
    if not isinstance(review, str):
        raise ValueError("Review must be text")
    if not review.strip():
        raise ValueError("Please enter a customer review")
    return review.strip()


def get_groq_api_key():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        try:
            import streamlit as st
            api_key = st.secrets.get("GROQ_API_KEY")
        except Exception:
            api_key = None
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Add it to your local .env file "
            "or to Streamlit Community Cloud Secrets."
        )
    return api_key


def analyze_review(review):
    review = validate_review(review)
    model_config = load_model_config()
    prompt_config = load_prompt_config()

    client = Groq(api_key=get_groq_api_key())
    response = client.chat.completions.create(
        model=model_config["model_name"],
        messages=[
            {"role": "system", "content": prompt_config["system_prompt"]},
            {"role": "user", "content": f"Analyze this review: {review}"},
        ],
        temperature=model_config["temperature"],
        max_tokens=model_config["max_tokens"],
    )
    return response.choices[0].message.content
