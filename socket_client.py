import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect(("example.com", 80))

request = "GET / HTTP/1.0\r\nHost: example.com\r\n\r\n"
s.sendall(request.encode())

response = s.recv(4096)

print(response.decode(errors="replace"))

s.close()