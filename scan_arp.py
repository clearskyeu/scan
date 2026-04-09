from scapy.all import ARP, Ether, srp

import requests
import time 
 

def get_vendor(mac):
    try:
        url = f"http://api.macvendors.com/{mac}"
        response = requests.get(url, timeout=2)
        if  response.status_code == 200:
             return response.text
        return "Unknown"
    except:
        return "N/A (No Internet)"


target_ip = "192.168.3.23/24"
packet =  Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=target_ip)

print(f"[*] start arp {target_ip}...")

result = srp(packet, timeout=2, verbose=False)[0]

print("\n[+] detected devices:")
print(f"{'IP':<18}{'mac':<20}{'manufacturer'}")
print("-" * 65)

for sent, received in result:
    vendor = get_vendor(received.hwsrc)
    print(f"{received.psrc:<18}{received.hwsrc:<20}{vendor}")
    time.sleep(1)

