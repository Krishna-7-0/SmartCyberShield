import pandas as pd

# Create a small sample dataset for training
data = {
    "length": [10, 25, 55, 30, 80, 12, 45, 60, 20, 75],
    "https": [1, 1, 0, 1, 0, 1, 0, 0, 1, 0],
    "digits": [0, 2, 5, 0, 7, 1, 3, 6, 0, 9],
    "label":  [1, 1, 0, 1, 0, 1, 0, 0, 1, 0]  # 1=Safe, 0=Fake
}

df = pd.DataFrame(data)
df.to_csv("phishing_data.csv", index=False)
print("✅ phishing_data.csv created successfully!")
