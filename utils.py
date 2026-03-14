# ============================================
#   utils.py -- Helper/Utility Functions
#   FIXED: No Unicode symbols for Windows
# ============================================

import datetime
import os
from config import SERVICES

# -- Get current timestamp --------------------
def get_timestamp():
    return datetime.datetime.now().strftime("%H:%M:%S")

# -- Get full date + time ---------------------
def get_full_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# -- Get service name from port number --------
def get_service(port):
    return SERVICES.get(port, f"PORT-{port}")

# -- Create logs folder if not exists ---------
def setup_folders():
    os.makedirs("logs", exist_ok=True)
    print("[OK] Logs folder ready.")

# -- Format IP and port nicely ----------------
def format_address(ip, port):
    return f"{ip}:{port}"

# -- Check if IP is private/local -------------
def is_private_ip(ip):
    return (
        ip.startswith("192.168.") or
        ip.startswith("10.")      or
        ip.startswith("172.16.")  or
        ip == "127.0.0.1"
    )