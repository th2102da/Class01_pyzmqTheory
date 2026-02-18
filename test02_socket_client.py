# client_tcp.py
import socket
import time

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 5000))

# "Message-1", "Message-2" ... 5개를 아주 빠르게 보냄
for i in range(5):
    msg = f"Message-{i}"
    client_socket.send(msg.encode())
    # 딜레이 없이 연속 전송

client_socket.close()# client_tcp.py
import socket
import time

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 5000))

# "Message-1", "Message-2" ... 5개를 아주 빠르게 보냄
for i in range(5):
    msg = f"Message-{i}"
    client_socket.send(msg.encode())
    # 딜레이 없이 연속 전송

client_socket.close()