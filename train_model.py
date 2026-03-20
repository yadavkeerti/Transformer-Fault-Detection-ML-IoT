import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("classData.csv")

# -------------------------------
# STEP 1: Convert to positive values
# -------------------------------
data['Ia'] = abs(data['Ia'])
data['Ib'] = abs(data['Ib'])
data['Ic'] = abs(data['Ic'])

data['Va'] = abs(data['Va'])
data['Vb'] = abs(data['Vb'])
data['Vc'] = abs(data['Vc'])

# -------------------------------
# STEP 2: Scale voltage to real values
# -------------------------------
data['Va'] = data['Va'] * 1000
data['Vb'] = data['Vb'] * 1000
data['Vc'] = data['Vc'] * 1000

# -------------------------------
# STEP 3: Create Fault Labels
# -------------------------------
def get_fault(row):
    if row['G']==0 and row['C']==0 and row['B']==0 and row['A']==0:
        return "Normal"

    elif row['G']==1 and row['C']==0 and row['B']==0:
        return "Line-to-Ground Fault"

    elif row['B']==1 and row['C']==1:
        return "Line-to-Line Fault"

    elif row['G']==1 and row['B']==1:
        return "Double Line-to-Ground Fault"

    elif row['G']==1 and row['C']==1 and row['B']==1:
        return "Three-Phase Fault"

    else:
        return "Other Fault"
data['Fault'] = data.apply(get_fault, axis=1)

# -------------------------------
# STEP 4: Features and Labels
# -------------------------------
X = data[['Ia','Ib','Ic','Va','Vb','Vc']]
y = data['Fault']

# -------------------------------
# STEP 5: Train-Test Split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------------
# STEP 6: Train Model
# -------------------------------
model = RandomForestClassifier(n_estimators=100, max_depth=6)
model.fit(X_train, y_train)

# -------------------------------
# STEP 7: Accuracy
# -------------------------------
accuracy = model.score(X_test, y_test)
print("Accuracy:", accuracy)

# -------------------------------
# STEP 8: Save Model
# -------------------------------
joblib.dump(model, "model.pkl")

print("Model saved successfully ✅")