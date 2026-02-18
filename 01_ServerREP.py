import zmq

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")

print("Server Started (REP)")

while True:
    # 1. 클라이언트의 요청 수신 (Wait)
    message = socket.recv()
    print(f"[Server] Received: {message.decode()}")

    # 2. 처리 후 응답 전송 (필수)
    socket.send(b"World")