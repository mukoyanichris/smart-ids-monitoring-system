import pandas as pd
import os

def detect_suspicious_activity(file_path):

    # Correct way: just use the passed path
    df = pd.read_csv(file_path)
    
    # Convert timestamp
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Count requests per IP
    ip_counts = df['ip'].value_counts()

    suspicious = []

    for ip, count in ip_counts.items():
        if count > 3:
            suspicious.append((ip, count))

    return df, suspicious