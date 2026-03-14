# ============================================
#   logger.py -- Log Packets to File
#   FIXED: No Unicode symbols for Windows
# ============================================

from utils import get_full_timestamp
from config import LOG_FILE

# -- Write a line to log file -----------------
def log(message):
    timestamp = get_full_timestamp()
    entry = f"[{timestamp}] {message}"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry + "\n")

# -- Log TCP packet ---------------------------
def log_tcp(src, dst, service, flags):
    log(f"[TCP]  {src} >> {dst} | {service} | Flags:{flags}")

# -- Log UDP packet ---------------------------
def log_udp(src, dst, service):
    log(f"[UDP]  {src} >> {dst} | {service}")

# -- Log ICMP packet --------------------------
def log_icmp(src, dst, msg):
    log(f"[ICMP] {src} >> {dst} | {msg}")

# -- Log flood alert --------------------------
def log_alert(ip, count):
    log(f"[ALERT] FLOOD DETECTED from {ip} | Count:{count}")

# -- Log session summary ----------------------
def log_summary(total, tcp, udp, icmp):
    log(f"[SESSION END] Total:{total} TCP:{tcp} UDP:{udp} ICMP:{icmp}")