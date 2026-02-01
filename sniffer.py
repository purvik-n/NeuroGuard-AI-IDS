from scapy.all import sniff, IP, TCP, UDP
import csv
import os

# File to save data
FILE_NAME = "traffic.csv"

# Create the CSV file with headers if it doesn't exist
if not os.path.isfile(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["src_ip", "dst_ip", "protocol", "length"])

def process_packet(packet):
    """
    1. Extracts IP, Protocol, and Size.
    2. Prints to screen.
    3. Saves to traffic.csv.
    """
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        pkt_len = len(packet)
        
        protocol = "OTHER"
        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"

        # --- SAVE TO FILE ---
        with open(FILE_NAME, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([src_ip, dst_ip, protocol, pkt_len])

        # --- PRINT TO SCREEN ---
        print(f"SAVED: {src_ip} -> {dst_ip} | {protocol} | {pkt_len}")

print("👀 Sniffer started... Saving to traffic.csv...")
# Removed 'iface=None' so it finds your Wi-Fi automatically
sniff(prn=process_packet, count=20) 
print("✅ Done! 20 packets captured.")