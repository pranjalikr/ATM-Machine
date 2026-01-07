import streamlit as st

# Initialize session state
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "balance" not in st.session_state:
    st.session_state.balance = 10000
if "transactions" not in st.session_state:
    st.session_state.transactions = []

CORRECT_PIN = "2711"

st.title("🏧 ATM Machine System")

# Authentication
if not st.session_state.authenticated:
    st.subheader("🔐 User Authentication")
    pin = st.text_input("Enter PIN", type="password")

    if st.button("Login"):
        if pin == CORRECT_PIN:
            st.session_state.authenticated = True
            st.success("Login successful!")
        else:
            st.error("Incorrect PIN")

# ATM Menu
if st.session_state.authenticated:
    st.sidebar.title("ATM Menu")
    choice = st.sidebar.radio(
        "Select an option",
        ["Check Balance", "Deposit Money", "Withdraw Money", "Transaction History", "Logout"]
    )

    if choice == "Check Balance":
        st.subheader("💰 Account Balance")
        st.info(f"Your current balance is ₹{st.session_state.balance}")

    elif choice == "Deposit Money":
        st.subheader("➕ Deposit Money")
        amount = st.number_input("Enter deposit amount", min_value=1)

        if st.button("Deposit"):
            st.session_state.balance += amount
            st.session_state.transactions.append(f"Deposited ₹{amount}")
            st.success("Amount deposited successfully!")

    elif choice == "Withdraw Money":
        st.subheader("➖ Withdraw Money")
        amount = st.number_input("Enter withdrawal amount", min_value=1)

        if st.button("Withdraw"):
            if amount > st.session_state.balance:
                st.error("Insufficient balance!")
            else:
                st.session_state.balance -= amount
                st.session_state.transactions.append(f"Withdrew ₹{amount}")
                st.success("Please collect your cash")

    elif choice == "Transaction History":
        st.subheader("📄 Transaction Details")
        if not st.session_state.transactions:
            st.info("No transactions found")
        else:
            for t in st.session_state.transactions:
                st.write("•", t)

    elif choice == "Logout":
        st.session_state.authenticated = False
        st.success("Logged out successfully")
