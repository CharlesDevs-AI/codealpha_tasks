from scapy.all import sniff
from colorama import init, Fore
from packet_analyzer import process_packet

init(autoreset=True)

print("=" * 70)
print("        CodeAlpha Basic Network Sniffer")
print("=" * 70)
print("Capturing packets...")
print("Press CTRL + C to stop.")
print("=" * 70)

try:
    sniff(prn=process_packet, store=False)
except KeyboardInterrupt:
    print(Fore.RED + "\nSniffer stopped.")