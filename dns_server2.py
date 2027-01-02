import socket

records = {
    "library.school.local": "192.168.10.20",
    "portal.school.local": "192.168.10.21",
    "lab.school.local": "192.168.10.22",
    "mail.school.local": "192.168.10.23",
    "www.school.local": "192.168.10.24"
}

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

s.bind(("127.0.0.1", 7100))

print("DNS server running...")

while True:
    data, addr = s.recvfrom(1024)

    name = data.decode().strip().lower()

    ip = records.get(name, "Domain not found")

    print("Domain received:", name)
    print("IP address:", ip)

    s.sendto(ip.encode(), addr)