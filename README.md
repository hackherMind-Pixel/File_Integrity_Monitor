# File_Integrity_Monitor
This is a  Python script that takes a "snapshot" of a sensitive file (like /etc/passwd or a project folder) and alerts you immediately if a single character is changed.
# 🛡️ Project 4: Sentinel - Python File Integrity Monitor (FIM)

## 📌 Project Overview
**Sentinel** is a custom Python-based security tool designed to detect unauthorized modifications to sensitive system files. In a real-world environment, attackers often modify configuration files or inject backdoors. Sentinel uses cryptographic hashing to ensure the integrity of these files in real-time.

## 🚀 Key Features
* **SHA-256 Hashing:** Utilizes the `hashlib` library to generate unique digital fingerprints for monitored files.
* **Continuous Monitoring:** Implements a polling loop to verify file integrity every second.
* **Instant Alerting:** Provides immediate terminal notification if a file's hash changes, indicating potential tampering.
* **Lightweight:** Designed to run with minimal system overhead.![Alert and dummy file](https://github.com/user-attachments/assets/27e899b8-16cc-46f1-8067-90d1aff7752c)


## 🛠️ Technical Deep Dive: Why SHA-256?
I chose **SHA-256** (Secure Hash Algorithm 256-bit) because it is collision-resistant. Even a single character change (like changing an `allow` to a `deny`) will result in a completely different hash, making it impossible for an attacker to bypass detection by subtly altering the file.


## 💻 How to Use
1. **Clone the repository:**
   `git clone https://github.com/hackherMind-Pixel/File_Integrity_Monitor.git`
2. **Navigate to the directory:**
   `cd File_Integrity_Monitor`
3. **Run the tool:**
   `python3 sentinel.py`
4. **Test the Alert:**
   In a separate terminal, modify the target file:
   `echo "Unauthorized change" >> secret_data.txt`

## 📊 Use Case (The "Blue Team" Perspective)
This tool acts as a **Host-Based Intrusion Detection System (HIDS)** component. It is particularly useful for monitoring:
* `/etc/passwd` or `/etc/shadow` (User account security)
* Web server configuration files (.htaccess, nginx.conf)
* Application source code in production environments

---
**Developed by:** hackherMind-Pixel
**Focus:** Security Automation & Python for Cyber
