#!/usr/bin/env python3
import os
import sys
import time
import random
import socket
import requests

# ========== COLORS ==========
COLORS = [
    "\033[91m",  # Red
    "\033[92m",  # Green
    "\033[93m",  # Yellow
    "\033[94m",  # Blue
    "\033[95m",  # Magenta
    "\033[96m",  # Cyan
]
RESET = "\033[0m"

def color():
    return random.choice(COLORS)

# ========== BANNER ==========
def banner():
    os.system("clear")
    print(color() + r"""
███████╗██╗   ██╗███╗   ███╗
██╔════╝██║   ██║████╗ ████║
███████╗██║   ██║██╔████╔██║
╚════██║██║   ██║██║╚██╔╝██║
███████║╚██████╔╝██║ ╚═╝ ██║
╚══════╝ ╚═════╝ ╚═╝     ╚═╝
""" + RESET)
    print(color() + "   Vim OSINT Toolkit" + RESET)
    print(color() + "   Developed by Mamun" + RESET)
    print("-" * 40)

# ========== PORT SCAN ==========
def port_scan():
    host = input("Enter host/IP: ")
    ports = [21, 22, 80, 443, 8080]
    print("\nScanning ports...\n")
    for p in ports:
        s = socket.socket()
        s.settimeout(1)
        try:
            s.connect((host, p))
            print(f"[OPEN] Port {p}")
        except:
            pass
        s.close()

# ========== DNS LOOKUP (FIXED) ==========
def dns_lookup():
    domain = input("Enter domain: ").strip()
    try:
        ip = socket.gethostbyname(domain)
        print(f"\n[✔] Domain: {domain}")
        print(f"[✔] IP Address: {ip}\n")

        print("[+] All IPs:")
        for info in socket.getaddrinfo(domain, None):
            print(" -", info[4][0])

    except Exception as e:
        print(f"\n[!] DNS Lookup Failed: {e}")

# ========== USERNAME OSINT ==========
def username_osint():
    user = input("Enter username: ")
    sites = [
        "https://github.com/",
        "https://instagram.com/",
        "https://twitter.com/",
        "https://tiktok.com/@",
        "https://facebook.com/",
        "https://medium.com/@",
        "https://www.pinterest.com/",
        "https://www.youtube.com/@"
    ]

    print("\nChecking username...\n")
    for site in sites:
        url = site + user
        try:
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                print(f"[FOUND] {url}")
            else:
                print(f"[NOT FOUND] {url}")
        except:
            print(f"[ERROR] {url}")

# ========== ZIP PASSWORD CHECK ==========
def zip_check():
    print("\n[!] Zip cracking demo only")
    print("Use educational purpose only\n")

# ========== GEO IP ==========
def geo_ip():
    ip = input("Enter IP: ")
    try:
        data = requests.get(f"http://ip-api.com/json/{ip}").json()
        for k, v in data.items():
            print(f"{k.capitalize():15}: {v}")
    except:
        print("Failed to fetch Geo IP")

# ========== WAF DETECTOR ==========
def waf_detector():
    url = input("Enter website URL: ")
    try:
        r = requests.get(url, timeout=5)
        headers = r.headers
        wafs = ["cloudflare", "sucuri", "akamai", "imperva"]
        found = False
        for h in headers.values():
            for w in wafs:
                if w.lower() in h.lower():
                    print(f"[✔] WAF Detected: {w}")
                    found = True
        if not found:
            print("[!] No WAF detected")
    except:
        print("Connection error")

# ========== MENU ==========
def menu():
    print("""
[1] Port Scan
[2] DNS Lookup
[3] Username OSINT
[4] Zip Password Check
[5] Geo IP Info
[6] WAF Detector
[0] Exit
-----------------------------------
""")

def main():
    while True:
        banner()
        menu()
        choice = input("Select option: ")

        if choice == "1":
            port_scan()
        elif choice == "2":
            dns_lookup()
        elif choice == "3":
            username_osint()
        elif choice == "4":
            zip_check()
        elif choice == "5":
            geo_ip()
        elif choice == "6":
            waf_detector()
        elif choice == "0":
            sys.exit()
        else:
            print("Invalid option")

        input("\nPress Enter to return...")

if __name__ == "__main__":
    main()
