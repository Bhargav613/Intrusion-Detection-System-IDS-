import csv
import time
from collections import defaultdict
from scapy.all import sniff, IP, TCP, UDP

# File to store live flow data
CSV_FILE = "live_flows.csv"

# Define CSV header (basic flow features)
FIELDS = [
    "src_ip", "dst_ip", "src_port", "dst_port",
    "protocol", "packet_count", "byte_count", "duration"
]

# Dictionary to hold flow data
flows = defaultdict(lambda: {
    "start_time": None,
    "packet_count": 0,
    "byte_count": 0
})

def process_packet(packet):
    global flows

    if IP not in packet:
        return  # Ignore non-IP packets

    src_ip = packet[IP].src
    dst_ip = packet[IP].dst
    proto = "TCP" if TCP in packet else "UDP" if UDP in packet else "OTHER"
    src_port = packet.sport if proto in ["TCP", "UDP"] else 0
    dst_port = packet.dport if proto in ["TCP", "UDP"] else 0

    key = (src_ip, dst_ip, src_port, dst_port, proto)

    if flows[key]["start_time"] is None:
        flows[key]["start_time"] = time.time()

    flows[key]["packet_count"] += 1
    flows[key]["byte_count"] += len(packet)

def save_flows_to_csv():
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS)

        for (src_ip, dst_ip, src_port, dst_port, proto), data in flows.items():
            duration = time.time() - data["start_time"] if data["start_time"] else 0
            writer.writerow([
                src_ip, dst_ip, src_port, dst_port, proto,
                data["packet_count"], data["byte_count"], round(duration, 2)
            ])

    print(f"[INFO] Saved {len(flows)} flows to {CSV_FILE}")

if __name__ == "__main__":
    print("[INFO] Capturing live flows... Press Ctrl+C to stop.")
    try:
        sniff(iface="VMware Network Adapter VMnet8", prn=process_packet, store=False)
    except KeyboardInterrupt:
        save_flows_to_csv()
        print("[INFO] Capture stopped.")
