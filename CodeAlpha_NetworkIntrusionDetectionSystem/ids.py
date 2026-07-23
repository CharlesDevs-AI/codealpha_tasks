from scapy.all import sniff, IP, TCP, ICMP
from colorama import Fore, Style, init
from collections import defaultdict
from datetime import datetime
from rules import SUSPICIOUS_PORTS, SYN_THRESHOLD

init(autoreset=True)

syn_count = defaultdict(int)


def log_event(message):
    with open("alerts.log", "a") as file:
        file.write(f"{datetime.now()} - {message}\n")


def analyze_packet(packet):
    if not packet.haslayer(IP):
        return

    src = packet[IP].src
    dst = packet[IP].dst

    if packet.haslayer(ICMP):
        msg = f"[ICMP] Ping detected: {src} -> {dst}"
        print(Fore.CYAN + msg)
        log_event(msg)

    if packet.haslayer(TCP):
        dport = packet[TCP].dport
        flags = packet[TCP].flags

        if flags == "S":
            syn_count[src] += 1

            if syn_count[src] >= SYN_THRESHOLD:
                msg = f"[ALERT] Possible SYN Scan from {src}"
                print(Fore.RED + msg)
                log_event(msg)

        if dport in SUSPICIOUS_PORTS:
            msg = f"[PORT] {src} accessed port {dport}"
            print(Fore.YELLOW + msg)
            log_event(msg)


print("=" * 60)
print("Network Intrusion Detection System (NIDS)")
print("=" * 60)
print("Monitoring network traffic... Press Ctrl+C to stop.\n")

sniff(prn=analyze_packet, store=False)