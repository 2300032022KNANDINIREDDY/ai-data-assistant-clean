import streamlit as st
import pandas as pd
import re

st.title("📊 AI Data Assistant")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.write("### Data Preview")
    st.dataframe(df.head())

    query = st.text_input("Ask a question:")

    if query:
        query_lower = query.lower()

        # Check if value exists
        if "present" in query_lower:
            numbers = re.findall(r'\d+', query)

            found = False
            for num in numbers:
                if df.astype(str).isin([num]).any().any():
                    found = True
                    break

            if found:
                st.success("✅ Yes, value is present in dataset")
            else:
                st.error("❌ Value not found")

        # Show summary
        elif "summary" in query_lower or "insight" in query_lower:
            st.write("### 📊 Data Summary")
            st.write(df.describe(include='all'))

        # Show columns
        elif "columns" in query_lower:
            st.write("### 📌 Columns")
            st.write(list(df.columns))

        # Show averages
        elif "average" in query_lower or "mean" in query_lower:
            st.write("### 📉 Averages")
            st.write(df.mean(numeric_only=True))

        else:
            st.info("Try: 'Is 123 present?', 'Show summary', 'Columns', 'Average'")