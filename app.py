import json
import time
import streamlit as st

from ai_engine import analyze_review
from experiment import log_experiment

st.set_page_config(page_title="AI Product Review Analyzer", page_icon="🤖")
st.title("AI Product Review Analyzer")
st.write("Analyze customer reviews using Generative AI and record each experiment.")

review = st.text_area("Enter customer review")

if st.button("Analyze Review"):
    if not review.strip():
        st.warning("Please enter a customer review.")
    else:
        try:
            with st.spinner("Analyzing review..."):
                start_time = time.time()
                result = analyze_review(review)
                execution_time = time.time() - start_time

            st.subheader("AI Analysis")
            st.write(result)

            with open("model_config.json", encoding="utf-8") as file:
                model_config = json.load(file)
            with open("prompt_config.json", encoding="utf-8") as file:
                prompt_config = json.load(file)

            log_experiment(
                model_config["model_version"],
                prompt_config["prompt_version"],
                model_config["model_name"],
                model_config["temperature"],
                review,
                result,
                round(execution_time, 3),
            )
            st.success("Experiment recorded successfully.")
            st.write(f"Execution time: {execution_time:.3f} seconds")
        except Exception as error:
            st.error(f"Unable to analyze this review: {error}")
