from scapy.all import sniff, IP, TCP, UDP

def packet_callback(packet):
    if IP in packet:
        ip_layer = packet[IP]
        print(f"[+] IP Packet: {ip_layer.src} -> {ip_layer.dst}")
        
        if TCP in packet:
            tcp_layer = packet[TCP]
            print(f"    [TCP] Port {tcp_layer.sport} -> {tcp_layer.dport}")
        elif UDP in packet:
            udp_layer = packet[UDP]
            print(f"    [UDP] Port {udp_layer.sport} -> {udp_layer.dport}")
        print("-" * 50)

print("[*] Starting packet sniffer...")
sniff(prn=packet_callback, store=0)