# server_zmq.py
import zmq

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")

while True:
    # Framing이 되어 있으므로, 한 번 recv()에 정확히 하나의 메시지만 옴
    message = socket.recv()
    print(f"받은 메시지: {message.decode()}")
    socket.send(b"ACK") # 응답 전송