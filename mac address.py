import socket
import uuid

# Get IP address
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
print(f"IP Address: {ip_address}")

# Get MAC address
mac_address = ':'.join(['{:02x}'.format((uuid.getnode() >> ele) & 0xff)for ele in range(40, -1, -8)])
print(f"MAC Address: {mac_address}")