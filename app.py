import streamlit as st
import pandas as pd
import plotly.express as px
import ollama  # For running LLaMA locally via Ollama
from dotenv import load_dotenv
import os

from finance_utils import format_user_profile  # Your existing helper function

# Streamlit page settings
st.set_page_config(page_title="💸 Finance Copilot", layout="wide")
st.title("💸 LLM-Powered Finance Copilot (Local LLaMA Edition)")

# Upload CSV
uploaded_file = st.file_uploader("📂 Upload your financial summary CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("✅ File uploaded successfully!")

    # User selection
    user_options = [
        f"User {i}: {row['Name']}" if 'Name' in df.columns else f"User {i}"
        for i, row in df.iterrows()
    ]
    selected_user = st.selectbox("👤 Select a user to analyze", user_options)
    user_index = user_options.index(selected_user)
    user_row = df.iloc[user_index]

    st.success(f"✅ Loaded: {selected_user}")

    # Tabs for organization
    tab1, tab2, tab3 = st.tabs(["👤 Profile & Summary", "📊 Visual Insights", "🤖 Finance Copilot"])

    # Tab 1: Metrics
    with tab1:
        st.subheader("📋 Financial Profile Overview")
        col1, col2, col3 = st.columns(3)
        col1.metric("💰 Income", f"${user_row['Income']:,.0f}")
        col2.metric("🏠 Rent", f"${user_row['Rent']:,.0f}")
        col3.metric("💳 Disposable", f"${user_row['Disposable_Income']:,.0f}")

        col4, col5, col6 = st.columns(3)
        col4.metric("💲 Groceries", f"${user_row['Groceries']:,.0f}")
        col5.metric("🚗 Transport", f"${user_row['Transport']:,.0f}")
        col6.metric("🌟 Savings Goal", f"${user_row['Desired_Savings']:,.0f}")

    # Tab 2: Visuals
    with tab2:
        st.subheader("📊 Expense Breakdown")
        expense_data = {
            "Rent": user_row["Rent"],
            "Groceries": user_row["Groceries"],
            "Insurance": user_row["Insurance"],
            "Utilities": user_row["Utilities"],
            "Transport": user_row["Transport"]
        }
        pie_df = pd.DataFrame(expense_data.items(), columns=["Category", "Amount"])
        pie_fig = px.pie(pie_df, names='Category', values='Amount', title="Expense Distribution", hole=0.4)
        st.plotly_chart(pie_fig, use_container_width=True)

        st.subheader("📉 Income vs Expenses")
        total_expense = sum(expense_data.values())
        bar_df = pd.DataFrame({
            "Type": ["Income", "Total Expenses", "Disposable Income", "Desired Savings"],
            "Amount": [
                user_row["Income"],
                total_expense,
                user_row["Disposable_Income"],
                user_row["Desired_Savings"]
            ]
        })
        bar_fig = px.bar(bar_df, x="Type", y="Amount", color="Type", text="Amount")
        st.plotly_chart(bar_fig, use_container_width=True)

    # Tab 3: LLaMA local AI assistant
    with tab3:
        st.subheader("💬 Ask a Financial Question")
        question = st.text_input("Example: How can this user save more each month?")

        if question:
            with st.spinner("🤖 Thinking with LLaMA..."):
                try:
                    # Format the prompt with user profile + question
                    full_prompt = (
                        f"{format_user_profile(user_row.to_dict())}\n\n"
                        f"User Question: {question}\n\n"
                        "Provide a helpful, clear, and concise financial recommendation."
                    )

                    # Run locally with Ollama (LLaMA 3 or Mistral)
                    response = ollama.chat(
                        model="llama3",  # change to "mistral" for faster performance
                        messages=[
                            {"role": "system", "content": "You are a finance assistant that gives helpful, concise advice."},
                            {"role": "user", "content": full_prompt}
                        ]
                    )

                    # Extract the answer
                    answer = response["message"]["content"]

                    st.markdown("### 💡 LLaMA Copilot Suggestion")
                    st.success(answer)

                except Exception as e:
                    st.error(f"Error from LLaMA/Ollama: {e}")

else:
    st.info("📂 Please upload a financial CSV file to get started.")
