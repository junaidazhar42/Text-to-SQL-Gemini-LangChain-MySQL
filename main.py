# main.py
import streamlit as st
from langchain_helper import ask_sql

st.set_page_config(page_title="BMW Sales Q&A", page_icon="🚗", layout="centered")

st.title("🚗 BMW Sales Data Explorer (Gemini + LangChain + MySQL)")
st.markdown(
    "Ask questions in plain English and see the SQL Gemini generates!"
)

# 🔹 Input box
question = st.text_area("💬 Enter your question:", height=100,
                        placeholder="Examples: \n• How many car models are there? ")

# 🔹 Button to run query
if st.button("🔍 Run Query"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating SQL and fetching data..."):
            sql, df = ask_sql(question)

        st.subheader("🧠 Generated SQL Query")
        st.code(sql, language="sql")

        if not df.empty:
            st.subheader("📊 Query Result")
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No results found for this query.")
