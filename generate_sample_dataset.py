# generate_sample_dataset.py
"""
Creates a small demo phishing_data.csv with labeled URLs for quick demo / testing.
"""
import pandas as pd

def main():
    data = [
        # legitimate
        ('https://www.google.com', 0),
        ('https://stackoverflow.com/questions', 0),
        ('https://www.bankofindia.co.in/login', 0),
        # phishing-like
        ('http://secure-login.bankofindia-login.tk', 1),
        ('http://192.168.0.5/login', 1),
        ('http://www.bankofindia.verify-account.com', 1),
        ('http://paypal-security-check.ml/verify', 1),
        # tricky
        ('https://accounts-google.com/signin', 1),
        ('https://mybank.co.in.user.verify-login.ga', 1),
        ('https://github.com/user/repo', 0)
    ]
    df = pd.DataFrame(data, columns=['url', 'label'])
    df.to_csv('phishing_data.csv', index=False)
    print("Wrote phishing_data.csv with", len(df), "rows.")

if __name__ == '__main__':
    main()
