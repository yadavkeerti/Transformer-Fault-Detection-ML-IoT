import serial
import joblib
import pandas as pd
import streamlit as st

# Load model
model = joblib.load("model.pkl")

# Serial connection (will work after ESP32 connected)
try:
    ser = serial.Serial('COM3', 115200)
except:
    ser = None

st.title("⚡ Smart Transformer Fault Detection System")

data_log = []

while True:
    if ser:
        line = ser.readline().decode().strip()
        values = line.split(",")

        if len(values) == 6:
            Ia, Ib, Ic, Va, Vb, Vc = map(int, values)

            # Show live values
            st.write(f"Ia={Ia}, Ib={Ib}, Ic={Ic}")
            st.write(f"Va={Va}, Vb={Vb}, Vc={Vc}")

            data = [[Ia, Ib, Ic, Va, Vb, Vc]]

            prediction = model.predict(data)

            st.subheader(f"Prediction: {prediction[0]}")

            # Alert
            if prediction[0] != "Normal":
                st.error("⚠ Fault Detected")
            else:
                st.success("System Normal")

            # Graph
            data_log.append([Ia, Ib, Ic, Va, Vb, Vc])

            df = pd.DataFrame(data_log, columns=["Ia","Ib","Ic","Va","Vb","Vc"])
            st.line_chart(df)
