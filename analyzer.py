# ============================================
#   analyzer.py -- Packet Analysis Logic
#   FIXED: No Unicode symbols for Windows
# ============================================

from scapy.all import IP, TCP, UDP, ICMP
from collections import Counter
from utils import get_timestamp, get_service, format_address
from display import print_tcp, print_udp, print_icmp, print_alert
from logger import log_tcp, log_udp, log_icmp, log_alert
from config import FLOOD_THRESHOLD

# -- Counters ---------------------------------
ip_counter  = Counter()
tcp_count   = 0
udp_count   = 0
icmp_count  = 0
total_count = 0

# -- Analyze each packet ----------------------
def analyze(packet):
    global tcp_count, udp_count, icmp_count, total_count
    total_count += 1
    timestamp = get_timestamp()

    # -- TCP Packet ---------------------------
    if IP in packet and TCP in packet:
        tcp_count += 1
        src = format_address(packet[IP].src, packet[TCP].sport)
        dst = format_address(packet[IP].dst, packet[TCP].dport)
        service = get_service(packet[TCP].dport)
        flags   = packet[TCP].flags

        print_tcp(timestamp, src, dst, service, flags)
        log_tcp(src, dst, service, flags)

    # -- UDP Packet ---------------------------
    elif IP in packet and UDP in packet:
        udp_count += 1
        src = format_address(packet[IP].src, packet[UDP].sport)
        dst = format_address(packet[IP].dst, packet[UDP].dport)
        service = get_service(packet[UDP].dport)

        print_udp(timestamp, src, dst, service)
        log_udp(src, dst, service)

    # -- ICMP Packet --------------------------
    elif IP in packet and ICMP in packet:
        icmp_count += 1
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        icmp_type = packet[ICMP].type
        msg = "Echo Request (Ping)" if icmp_type == 8 else "Echo Reply"

        print_icmp(timestamp, src_ip, dst_ip, msg)
        log_icmp(src_ip, dst_ip, msg)

        # -- Flood Detection ------------------
        ip_counter[src_ip] += 1
        if ip_counter[src_ip] == FLOOD_THRESHOLD:
            print_alert(src_ip, ip_counter[src_ip])
            log_alert(src_ip, ip_counter[src_ip])

# -- Get final stats --------------------------
def get_stats():
    return total_count, tcp_count, udp_count, icmp_count