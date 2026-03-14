import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from scapy.all import sniff
from analyzer import analyze, get_stats
from display import print_banner
from logger import log
from utils import setup_folders
from config import CAPTURE_FILTER, INTERFACE, MAX_PACKETS

stop_sniffing = False

def stop_filter(packet):
    return stop_sniffing

def start():
    global stop_sniffing

    setup_folders()
    print_banner()
    log("===== SESSION STARTED =====")

    try:
        sniff(
            filter=CAPTURE_FILTER,
            iface=INTERFACE if INTERFACE else None,
            count=MAX_PACKETS,
            prn=analyze,
            stop_filter=stop_filter,
            store=False
        )

    except KeyboardInterrupt:
        stop_sniffing = True
        print("\n[STOPPED] Ctrl+C detected...")

    except PermissionError:
        print("\n[ERROR] Run VS Code as Administrator!")

    except Exception as e:
        print(f"\n[ERROR] {e}\n")

    finally:
        print("\n")
        print("=" * 55)
        print("   [+] FINAL SUMMARY")
        print("=" * 55)
        total, tcp, udp, icmp = get_stats()
        print(f"   Total Packets : {total}")
        print(f"   TCP  Packets  : {tcp}")
        print(f"   UDP  Packets  : {udp}")
        print(f"   ICMP Packets  : {icmp}")
        print(f"   Log saved to  : logs/packets.log")
        print("=" * 55)
        print("[OK] Sniffer stopped. Goodbye!")
        log(f"===== SESSION ENDED | Total:{total} =====")

if __name__ == "__main__":
    start()
