import streamlit as st
from backend import generate_reply
from utils import save_profile, load_profiles, simple_budget
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(page_title="Personal Finance Chatbot", layout="centered")

# Initialize session state variables
defaults = {
    "history": [],
    "name": "",
    "monthly_income": 0.0,
    "role": "Student",
    "country": "IN",
    "chat_input": ""   # changed from user_input to chat_input
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

st.title("Personal Finance Chatbot")

# Sidebar: user profile
with st.sidebar.form("profile_form"):
    st.header("Your profile")
    name = st.text_input("Name", value=st.session_state.name)
    role_options = ["Student", "Professional", "Retiree", "Other"]
    role = st.selectbox(
        "Role", role_options,
        index=role_options.index(st.session_state.role if st.session_state.role in role_options else "Student")
    )
    monthly_income = st.number_input(
        "Monthly income (₹)", min_value=0.0, value=float(st.session_state.monthly_income)
    )
    country_options = ["IN", "US", "Other"]
    country = st.selectbox(
        "Country", country_options,
        index=country_options.index(st.session_state.country if st.session_state.country in country_options else "IN")
    )

    submit = st.form_submit_button("Save profile")
    if submit:
        profile = {
            "name": name,
            "role": role,
            "monthly_income": monthly_income,
            "country": country
        }
        save_profile(profile)
        st.session_state.name = name
        st.session_state.role = role
        st.session_state.monthly_income = monthly_income
        st.session_state.country = country
        st.success("Profile saved. You can use it in chat now.")

st.subheader("Chat")

# Input box
input_text = st.text_input(
    "Ask a question about savings, taxes, budgeting or investing",
    value=st.session_state.chat_input,
    key="chat_input"
)

col1, col2 = st.columns([3, 1])
with col2:
    if st.button("Use sample"):
        st.session_state.chat_input = "I earn ₹50000 a month. How should I allocate for saving and investing?"
        st.experimental_rerun()

# Send message
if st.button("Send") and input_text.strip():
    profile = {
        "monthly_income": st.session_state.monthly_income,
        "role": st.session_state.role,
        "country": st.session_state.country
    }
    reply = generate_reply(
        user_id=st.session_state.name or "default",
        message=input_text,
        profile=profile
    )
    st.session_state.history.append({
        "user": input_text,
        "assistant": reply
    })
    st.session_state.chat_input = ""  # safely clear after send
    st.experimental_rerun()

# Show last 10 messages
for msg in reversed(st.session_state.history[-10:]):
    st.markdown(f"**You:** {msg['user']}")
    st.markdown(f"**Assistant:** {msg['assistant']}")

# Visual budget if profile exists
if st.session_state.monthly_income > 0:
    b = simple_budget(st.session_state.monthly_income)
    st.subheader("Suggested monthly allocation")

    df = pd.DataFrame([
        {"category": "Savings", "amount": b["savings"]},
        {"category": "Investments", "amount": b["investments"]},
        {"category": "Spending", "amount": b["spending"]},
        {"category": "Fixed expenses", "amount": b["fixed_expenses"]}
    ])
    st.table(df)

    # Pie chart
    fig, ax = plt.subplots()
    ax.pie(df["amount"], labels=df["category"], autopct='%1.1f%%')
    ax.set_title("Monthly allocation")
    st.pyplot(fig)

# Export conversation to text
if st.session_state.history:
    txt = "\n".join([f"You: {m['user']}\nAssistant: {m['assistant']}\n" for m in st.session_state.history])
    st.download_button("Download conversation", txt, file_name="conversation.txt")
