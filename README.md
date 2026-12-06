# broken-brute-force-protection-bypass
Solution script for the "Broken Brute-Force Protection" lab on PortSwigger Web Security Academy. Automatically bypasses IP-based brute-force restrictions by periodically logging in with a valid user account to reset the failure counter, then continues password cracking.
# Broken Brute-Force Protection Bypass

> Python solution for PortSwigger Web Security Academy — Lab: Broken Brute-Force Protection

## 📋 Overview

This script demonstrates a practical bypass for IP-based brute-force protection. The lab enforces a rate-limiting mechanism that blocks an IP address after a small number of consecutive failed login attempts. The flaw lies in how the protection is implemented: **successfully logging into any valid account resets the failure counter**, allowing an attacker to continue guessing passwords indefinitely.

## ⚙️ How It Works

| Step | Action |
|------|--------|
| 1 | Attempt each password from the dictionary against the target account |
| 2 | After every `LIMIT - 1` failed attempts, authenticate using a known valid account |
| 3 | The valid login triggers the application to reset the failed-attempt counter |
| 4 | Repeat — the IP address is never blocked while the attack completes |

## 🔧 Requirements

- Python 3.6+
- `requests` library

```bash
pip install requests
 
 
📁 Files
 
File Description 
 broken_brute_force_protection.py  Main exploitation script 
 default-passwords.txt  Password dictionary file 
 README.md  This file 
 
🚀 Configuration
 
Edit the following constants at the beginning of the script before execution:
 
python
  
# Target login endpoint
TARGET_URL = "https://<YOUR-LAB-ID>.web-security-academy.net/login"

# Account whose password you are cracking
TARGET_USER = "carlos"

# Your valid credentials (resets the failure counter)
VALID_USER = "wiener"
VALID_PASS = "peter"

# Path to your password dictionary
PASSWORD_FILE = "default-passwords.txt"

# Number of failures before IP block (lab default = 3)
BLOCK_THRESHOLD = 3
 
 
▶️ Usage
 
bash
  
# Run the attack
python broken_brute_force_protection.py
 
 
Expected output:
 
plaintext
  
[  1/100] Trying: 123456           --> Failed
[  2/100] Trying: password         --> Failed
[  3/100] Trying: 123456789        --> Failed
[!] Resetting failure counter — logging in with valid account...
[  4/100] Trying: qwerty           --> Failed
...

[+] SUCCESS! Password found: ********
 
 
⚠️ Important Notes
 
- Educational Use Only: This script is intended for learning purposes and authorized security testing. Always obtain explicit permission before testing systems you do not own.
- Lab Environment: Ensure the PortSwigger lab instance is active and accessible before running. Connection errors typically indicate an expired session — refresh the lab page and retry.
- File Paths: Place  default-passwords.txt  in the same directory as the script, or update  PASSWORD_FILE  with the full path to your dictionary.
 
📝 Technical Details
 
- Detection Mechanism: The application tracks failed attempts per source IP address.
- Bypass Vector: A successful authentication from the same IP address clears the failure counter immediately, regardless of how many previous attempts failed.
- Impact: An attacker can enumerate an unlimited number of passwords without triggering the IP block, significantly reducing the time required to brute-force accounts.
 
📌 Reference
 
- Lab Source: PortSwigger Web Security Academy — Broken Brute-Force Protection
- Category: Authentication Vulnerability / Brute-Force Protection Bypass
- Skill Level: Practitioner
 
 
 
© 2026 | For Educational Purposes Only










