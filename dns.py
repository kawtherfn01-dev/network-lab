

import socket

domain = "google.com"

ip = socket.gethostbyname(domain)

print("Domain:", domain)
print("IP:", ip)
