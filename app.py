import streamlit as st
from detector import detect_suspicious_activity
import matplotlib.pyplot as plt

st.title("🔐 Smart IDS Monitoring Dashboard")

# Load data
df, suspicious = detect_suspicious_activity("data/logs.csv")

# Show raw data
st.subheader("📄 Log Data")
st.write(df)

# Show suspicious IPs
st.subheader("🚨 Suspicious Activity")
if suspicious:
    for ip, count in suspicious:
        st.error(f"IP {ip} has {count} requests (Possible attack)")
else:
    st.success("No suspicious activity detected")

# Visualization
st.subheader("📊 Requests per IP")
ip_counts = df['ip'].value_counts()

fig, ax = plt.subplots()
ip_counts.plot(kind='bar', ax=ax)
plt.xlabel("IP Address")
plt.ylabel("Number of Requests")

st.pyplot(fig)