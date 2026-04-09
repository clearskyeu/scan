import socket

target = "192.168.3.1"

ports = [21, 22, 80, 443, 3306, 8080]

print(f" ...scannig ports {target}...")

for port in ports:  
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
 

    result = s.connect_ex((target, port))

    if result == 0: 
        print(f" port {port:4} [openned]")
    else:
        print(f" port {port:4} [closed]")

    s.close()


print("scanning finished")
