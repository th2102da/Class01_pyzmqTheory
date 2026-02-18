# client_zmq.py
import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5555")

for i in range(5):
    msg = f"Message-{i}"
    socket.send(msg.encode())
    # PyZMQ가 내부적으로 Length 정보를 헤더에 넣어 전송함
    
    _ = socket.recv() # ACK 대기