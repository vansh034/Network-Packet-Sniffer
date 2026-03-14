# ============================================
#   config.py — Project Settings
# ============================================

# How many packets before flood alert
FLOOD_THRESHOLD = 20

# Log file path
LOG_FILE = "logs/packets.log"

# Packet capture filter
# Options: "tcp", "udp", "icmp", "" (all)
CAPTURE_FILTER = ""

# Network interface
# Windows: "Wi-Fi" or "Ethernet"
# Linux:   "eth0" or "wlan0"
# Empty = auto detect
INTERFACE = ""

# Max packets to capture (0 = infinite)
MAX_PACKETS = 0

# Known services/ports
SERVICES = {
    80:   "HTTP",
    443:  "HTTPS",
    53:   "DNS",
    21:   "FTP",
    22:   "SSH",
    25:   "SMTP",
    110:  "POP3",
    143:  "IMAP",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-ALT",
    27017:"MongoDB",
    5432: "PostgreSQL"
}