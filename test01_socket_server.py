# server_tcp.py
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('127.0.0.1', 5000))
server_socket.listen()

print("대기 중...")
conn, addr = server_socket.accept()

while True:
    # 1024바이트씩 읽어들임
    data = conn.recv(1024)
    if not data:
        break
    # 받은 데이터 그대로 출력
    print(f"받은 데이터: {data.decode()}")

conn.close()