import streamlit as st
import pandas as pd
from smolagents import CodeAgent, LiteLLMModel
import os

st.title("Data Science Assistant Agent")

# 1. Setup the Model using the LiteLLM wrapper (it handles HF API perfectly)
# This will use Qwen2.5-Coder-32B via the API
model = LiteLLMModel(
    model_id="huggingface/Qwen/Qwen2.5-Coder-32B-Instruct",
    api_key=os.getenv("HF_TOKEN"),
)

# 2. Initialize the Agent
agent = CodeAgent(
    tools=[],
    model=model,
    additional_authorized_imports=["pandas", "numpy", "matplotlib.pyplot", "seaborn"],
)

# 3. Streamlit UI
uploaded_file = st.file_uploader("Upload your CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Data Preview", df.head())

    user_query = st.text_input(
        "What should do you want done with this data?", "Example: Perform a basic EDA"
    )

    if st.button("Run Analysis"):
        with st.spinner("Qwen is thinking and coding..."):
            # Initial prompt for the model, giving the model the csv columns, data types of the columns, and what the user wants done to the dataset
            prompt = f"The user has uploaded a dataset. Columns: {list(df.columns)}. Data types: {df.dtypes}. Task: {user_query}"
            # making sure that the
            result = agent.run(
                f"The user uploaded a dataset with columns: {list(df.columns)}. Task: {user_query}",
                additional_args={"df": df},
            )
            st.write(result)
