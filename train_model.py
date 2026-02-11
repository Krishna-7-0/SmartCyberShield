# train_model.py
"""
Train a simple URL-based phishing detector and save the model to model.pkl.
Expects a CSV named 'phishing_data.csv' with columns: url,label
label: 1 -> phishing, 0 -> legitimate
"""
import re
import pandas as pd
import numpy as np
from urllib.parse import urlparse
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib

def extract_features_from_url(url):
    """Extract simple, explainable features from a URL string."""
    u = url.strip().lower()
    parsed = urlparse(u if '://' in u else 'http://' + u)
    domain = parsed.netloc
    path = parsed.path
    features = {}
    features['url_length'] = len(u)
    features['domain_length'] = len(domain)
    features['path_length'] = len(path)
    features['count_dots'] = u.count('.')
    features['count_hyphens'] = u.count('-')
    features['count_at'] = u.count('@')
    features['count_query'] = u.count('?')
    features['count_equal'] = u.count('=')
    features['has_https'] = 1 if u.startswith('https') else 0
    features['has_ip'] = 1 if re.match(r'.*\d+\.\d+\.\d+\.\d+.*', domain) else 0
    features['count_digits'] = sum(c.isdigit() for c in u)
    features['subdomain_count'] = domain.count('.')  # rough
    features['suspicious_tld'] = 1 if domain.endswith(('.tk', '.ml', '.cf', '.ga', '.gq')) else 0
    return features

def df_from_urls(urls):
    rows = [extract_features_from_url(u) for u in urls]
    return pd.DataFrame(rows)

def main():
    try:
        df = pd.read_csv('phishing_data.csv')  # expects columns url,label
        if 'url' not in df.columns or 'label' not in df.columns:
            raise Exception("CSV must have 'url' and 'label' columns.")
    except Exception as e:
        print("Error loading phishing_data.csv:", e)
        print("Try running generate_sample_dataset.py to create a demo dataset.")
        return

    X = df_from_urls(df['url'].astype(str).tolist())
    y = df['label'].astype(int).values

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # Train model
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    preds = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, preds))
    print(classification_report(y_test, preds))

    # Save model + feature columns
    joblib.dump({'model': model, 'feature_cols': X.columns.tolist()}, 'model.pkl')
    print("Saved model to model.pkl")

if __name__ == '__main__':
    main()

