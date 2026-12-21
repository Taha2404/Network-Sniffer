"""
=====================================================================
 TASK 1 - BASIC NETWORK SNIFFER
 Arch Technologies - Cyber Security Internship (Month 1)
=====================================================================

WHAT THIS PROGRAM DOES
-----------------------
This is a beginner-friendly network sniffer. It listens to network
traffic on YOUR OWN computer / network interface and prints useful
information about each packet it sees:

    - Source IP address
    - Destination IP address
    - Protocol (TCP / UDP / ICMP / Other)
    - Source port (if TCP/UDP)
    - Destination port (if TCP/UDP)
    - Total packet length (in bytes)

IMPORTANT - EDUCATIONAL / AUTHORIZED USE ONLY
-----------------------------------------------
Only run this on a network and device you own or are explicitly
authorized to monitor (e.g. your personal laptop's own Wi-Fi/Ethernet
connection). Capturing traffic on networks you do not own or do not
have permission to monitor is illegal in most places. This script is
for learning how packets are structured - nothing more.

HOW IT WORKS (short version)
------------------------------
We use the 'scapy' library, which gives us an easy Python function
called sniff(). Every time a packet arrives on the network interface,
scapy calls our function (process_packet) and hands us the packet.
We then pull out the fields we care about and print them neatly.
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime

# A simple counter so we can number the packets in our output
packet_count = 0


def process_packet(packet):
    """
    This function runs automatically for every packet that scapy
    captures. 'packet' is a single network packet object.
    """
    global packet_count

    # We only care about packets that have an IP layer.
    # (Some low-level packets, like pure ARP, do not have one.)
    if IP in packet:
        packet_count += 1

        ip_layer = packet[IP]
        src_ip = ip_layer.src
        dst_ip = ip_layer.dst
        length = len(packet)  # total packet size in bytes
        timestamp = datetime.now().strftime("%H:%M:%S")

        # Work out the protocol name and ports (if any)
        if TCP in packet:
            proto = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
        elif UDP in packet:
            proto = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport
        elif ICMP in packet:
            proto = "ICMP"
            src_port = "-"
            dst_port = "-"
        else:
            proto = "OTHER"
            src_port = "-"
            dst_port = "-"

        # Print a clean, readable line for this packet
        print(f"[{packet_count:04}] {timestamp} | "
              f"{proto:5} | "
              f"{src_ip}:{src_port}  ->  {dst_ip}:{dst_port} | "
              f"Length: {length} bytes")


def main():
    print("=" * 70)
    print(" BASIC NETWORK SNIFFER - Arch Technologies Internship (Task 1)")
    print("=" * 70)
    print("Capturing packets on your local network interface...")
    print("Press CTRL + C to stop capturing.\n")

    # count=0 means "capture forever until the user stops it (Ctrl+C)"
    # If you only want to capture a fixed number of packets for a
    # screenshot, change count=0 to something like count=30.
    sniff(prn=process_packet, count=0, store=False)


if __name__ == "__main__":
    try:
        main()
    except PermissionError:
        print("\n[ERROR] Permission denied.")
        print("On Windows: make sure Npcap is installed and you are")
        print("running this script from an Administrator terminal.")
    except KeyboardInterrupt:
        print(f"\n\nCapture stopped by user. Total packets captured: {packet_count}")
