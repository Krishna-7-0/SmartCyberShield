from flask import Flask, render_template, request
import pickle
import numpy as np
import re

app = Flask(__name__)

# --- Load model ---
model = pickle.load(open("model.pkl", "rb"))

# --- Extract features ---
def extract_features(url):
    length = len(url)
    https = 1 if "https" in url else 0
    digits = len(re.findall(r'\d', url))
    return np.array([[length, https, digits]])

# --- Home page ---
@app.route('/')
def home():
    return render_template('index.html')

# --- Check website ---
@app.route('/check', methods=['POST'])
def check():
    url = request.form['url']
    features = extract_features(url)
    prediction = model.predict(features)[0]

    if prediction == 1:
        result = "✅ Safe Website"
    else:
        result = "🚨 Fake or Suspicious Website"
    return render_template('index.html', result=result)

# --- Password strength checker ---
@app.route('/password')
def password_page():
    return render_template('password.html')

@app.route('/check_password', methods=['POST'])
def check_password():
    password = request.form['password']

    # simple password check
    score = 0
    if len(password) >= 8: score += 1
    if re.search(r"[A-Z]", password): score += 1
    if re.search(r"[a-z]", password): score += 1
    if re.search(r"[0-9]", password): score += 1
    if re.search(r"[@$!%*?&]", password): score += 1

    if score <= 2:
        result = "⚠ Weak Password"
    elif score == 3 or score == 4:
        result = "🟡 Medium Strength Password"
    else:
        result = "✅ Strong Password"

    return render_template('password.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
