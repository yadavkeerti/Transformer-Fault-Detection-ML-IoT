import serial
import joblib

# Load ML model
model = joblib.load("model.pkl")

# Connect ESP32 (change COM port later)
ser = serial.Serial('COM3', 115200)

print("System Started... Waiting for data\n")

while True:
    line = ser.readline().decode().strip()
    
    values = line.split(",")

    if len(values) == 6:
        Ia, Ib, Ic, Va, Vb, Vc = map(int, values)

        print("\n--- LIVE DATA ---")
        print(f"Ia={Ia}, Ib={Ib}, Ic={Ic}")
        print(f"Va={Va}, Vb={Vb}, Vc={Vc}")

        data = [[Ia, Ib, Ic, Va, Vb, Vc]]

        prediction = model.predict(data)

        print("Prediction:", prediction[0])

        if prediction[0] != "Normal":
            print("⚠ FAULT DETECTED")
        else:
            print("✅ SYSTEM NORMAL")
