
import streamlit as st
import joblib

# Load trained model and vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Page configuration
st.set_page_config(
    page_title="SMS Spam Detection",
    page_icon="📩"
)

# Heading
st.title("📩 SMS Spam Detection")

st.write(
    "Enter an SMS message to check whether it is Spam or Ham."
)

# Input message
message = st.text_area("Enter your SMS message:")

# Predict button
if st.button("Predict"):

    if message.strip() == "":
        st.warning("Please enter a message!")

    else:
        # Convert text into numerical features
        message_vector = vectorizer.transform([message])

        # Predict
        prediction = model.predict(message_vector)[0]

        # Display result
        if prediction == 1:
            st.error("🚨 This message is SPAM!")
        else:
            st.success("✅ This message is HAM!")
