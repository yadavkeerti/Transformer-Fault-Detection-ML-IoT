import streamlit as st
import joblib

# Load trained model
model = joblib.load("model.pkl")

# Title
st.markdown("## ⚡ Smart Transformer Fault Detection System")

st.write("Enter real-time 3-phase electrical values:")

# -------------------------------
# REALISTIC INPUTS (UPDATED)
# -------------------------------

# Current (Amps)
Ia = st.slider("Ia (Current Phase A)", 0, 800, 100)
Ib = st.slider("Ib (Current Phase B)", 0, 300, 50)
Ic = st.slider("Ic (Current Phase C)", 0, 200, 20)

# Voltage (Volts)
Va = st.slider("Va (Voltage Phase A)", 0, 500, 220)
Vb = st.slider("Vb (Voltage Phase B)", 0, 500, 220)
Vc = st.slider("Vc (Voltage Phase C)", 0, 500, 220)

# -------------------------------
# PREDICTION
# -------------------------------
if st.button("🔍 Predict Fault"):

    data = [[Ia, Ib, Ic, Va, Vb, Vc]]

    # Show input nicely
    st.write("### 📊 Input Values")
    st.write(f"Ia: {Ia} A, Ib: {Ib} A, Ic: {Ic} A")
    st.write(f"Va: {Va} V, Vb: {Vb} V, Vc: {Vc} V")

    prediction = model.predict(data)

    st.write("### 🧠 Prediction")
    st.subheader(f"{prediction[0]}")

    # -------------------------------
    # ALERT SYSTEM
    # -------------------------------
    if prediction[0] != "Normal":
        st.error("⚠ Fault Detected!")
        st.write("Status: FAULT CONDITION ⚡")
    else:
        st.success("✅ System Normal")
        st.write("Status: SAFE")
