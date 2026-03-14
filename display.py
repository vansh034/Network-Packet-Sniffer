# ============================================
#   display.py -- Terminal Display Functions
#   FIXED: No Unicode symbols for Windows
# ============================================

from colorama import Fore, Style, init
init()

# -- Print welcome banner -----------
def print_banner():
    print(f"{Fore.MAGENTA}")
    print("=" * 55)
    print("    [*] Network Packet Sniffer Tool")
    print("        Built with Python + Scapy")
    print("        Author: Your Name")
    print("=" * 55)
    print(f"{Style.RESET_ALL}")
    print("  Color Guide:")
    print(f"  {Fore.GREEN}[TCP]{Style.RESET_ALL}   = Green  >> Web, SSH, FTP traffic")
    print(f"  {Fore.YELLOW}[UDP]{Style.RESET_ALL}   = Yellow >> DNS, streaming traffic")
    print(f"  {Fore.CYAN}[ICMP]{Style.RESET_ALL}  = Cyan   >> Ping packets")
    print(f"  {Fore.RED}[ALERT]{Style.RESET_ALL} = Red    >> Suspicious activity")
    print(f"\n  Press Ctrl+C to stop.\n")
    print("-" * 55)

# -- Print TCP packet ---------------
def print_tcp(timestamp, src, dst, service, flags):
    print(
        f"[{timestamp}] "
        f"{Fore.GREEN}[TCP]{Style.RESET_ALL}  "
        f"{src} >> {dst} "
        f"| {Fore.CYAN}{service}{Style.RESET_ALL} "
        f"| Flags:{flags}"
    )

# -- Print UDP packet -------------
def print_udp(timestamp, src, dst, service):
    print(
        f"[{timestamp}] "
        f"{Fore.YELLOW}[UDP]{Style.RESET_ALL}  "
        f"{src} >> {dst} "
        f"| {Fore.CYAN}{service}{Style.RESET_ALL}"
    )

# -- Print ICMP packet -------
def print_icmp(timestamp, src, dst, msg):
    print(
        f"[{timestamp}] "
        f"{Fore.CYAN}[ICMP]{Style.RESET_ALL} "
        f"{src} >> {dst} "
        f"| {msg}"
    )

# -- Print flood alert --------------
def print_alert(ip, count):
    print(
        f"{Fore.RED}"
        f"\n{'=' * 55}"
        f"\n[!!] FLOOD ALERT DETECTED!"
        f"\n     IP Address : {ip}"
        f"\n     Packets    : {count}"
        f"\n     Action     : Logged and Flagged"
        f"\n{'=' * 55}"
        f"{Style.RESET_ALL}"
    )

# -- Print stop summary ----
def print_summary(total, tcp, udp, icmp):
    print(f"\n{Fore.MAGENTA}")
    print("=" * 55)
    print("   [+] SESSION SUMMARY")
    print("=" * 55)
    print(f"   Total Packets : {total}")
    print(f"   TCP  Packets  : {tcp}")
    print(f"   UDP  Packets  : {udp}")
    print(f"   ICMP Packets  : {icmp}")
    print(f"   Logs saved to : logs/packets.log")
    print(f"{'=' * 55}{Style.RESET_ALL}\n")
def print_banner():
    print(f"{Fore.MAGENTA}")
    print("=" * 55)
    print("    [*] Network Packet Sniffer Tool")
    print("        Built with Python + Scapy")
    print("        Author: Vansh Modi")       # change here
    print("=" * 55)

