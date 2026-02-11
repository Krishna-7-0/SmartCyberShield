import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# --- Load or generate simple dataset ---
data = pd.read_csv("phishing_data.csv")

# Split into X (features) and y (labels)
X = data[["length", "https", "digits"]]
y = data["label"]

# --- Train model ---
model = RandomForestClassifier()
model.fit(X, y)

# --- Save model ---
pickle.dump(model, open("model.pkl", "wb"))
print("✅ New model.pkl created successfully!")
