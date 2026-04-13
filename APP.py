import streamlit as st
import joblib
import re

# 1. SETUP & PAGE CONFIG
st.set_page_config(page_title="AI Email Shield", page_icon="🛡️")
st.title("🛡️ AI Email Legitimacy Detector")
st.markdown("Paste the email content below to check if it's a Phishing attempt or Legitimate.")

# 2. LOAD THE BRAIN
@st.cache_resource # This keeps the model in memory so it's fast
def load_model():
    return joblib.load('email_trust_model.pkl')

model = load_model()

# 3. FEATURE EXTRACTION FUNCTION (The Logic)
def get_technical_flags(text):
    flags = []
    # Check for IP links
    if re.search(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', text):
        flags.append("⚠️ Contains an IP-based link (Common in scams)")
    # Check for @ trick
    if re.search(r'https?://[^ ]+@[^ ]+', text):
        flags.append("⚠️ Suspicious URL formatting detected (@ symbol)")
    # Check for urgency
    urgency_words = ['urgent', 'suspended', 'unauthorized', 'action required', 'login immediately']
    if any(word in text.lower() for word in urgency_words):
        flags.append("⚠️ High-urgency language detected")
    return flags

# 4. USER INTERFACE
email_input = st.text_area("Email Content:", placeholder="Paste the full email here...", height=250)

if st.button("Analyze Email"):
    if email_input:
        # Step A: AI Prediction
        prediction = model.predict([email_input])[0]
        confidence = model.predict_proba([email_input])[0][1]
        
        # Step B: Technical Check
        flags = get_technical_flags(email_input)
        
        st.divider()
        
        # Step C: THE FINAL VERDICT (The Judge)
        # If AI says Phish OR there are more than 2 technical red flags
        if prediction == 1 or len(flags) >= 2:
            st.error(f"### 🚩 RESULT: LIKELY PHISHING")
            st.warning(f"AI Confidence Score: {confidence*100:.2f}%")
        else:
            st.success(f"### ✅ RESULT: LIKELY LEGITIMATE")
            st.info(f"AI Trust Score: {(1-confidence)*100:.2f}%")

        # Step D: SHOW THE "WHY"
        with st.expander("Detailed Analysis"):
            st.write("**AI Analysis:** The model analyzed the language patterns and sentiment.")
            if flags:
                st.write("**Technical Red Flags Found:**")
                for f in flags:
                    st.write(f)
            else:
                st.write("No obvious technical red flags found.")
    else:
        st.warning("Please paste an email first!")
        
# C:/MyWorks/.venv/Scripts/streamlit.exe run "c:/MyWorks/Ai email project/app.py"
