from scapy.all import IP, TCP, UDP
from datetime import datetime
from colorama import Fore
from protocol_utils import get_protocol
from packet_logger import save_log

packet_count = 0


def process_packet(packet):
    global packet_count

    if packet.haslayer(IP):
        packet_count += 1

        timestamp = datetime.now().strftime("%H:%M:%S")
        src = packet[IP].src
        dst = packet[IP].dst
        protocol = get_protocol(packet)
        length = len(packet)

        src_port = "-"
        dst_port = "-"

        if packet.haslayer(TCP):
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport

        elif packet.haslayer(UDP):
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        output = (
            f"[{packet_count}] {timestamp}\n"
            f"Source      : {src}:{src_port}\n"
            f"Destination : {dst}:{dst_port}\n"
            f"Protocol    : {protocol}\n"
            f"Length      : {length} Bytes\n"
            f"{'-'*60}"
        )

        print(Fore.GREEN + output)
        save_log(output)