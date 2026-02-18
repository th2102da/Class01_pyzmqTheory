import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5555")

# 1. 요청 전송
print("[Client] Sending 'Hello'")
socket.send(b"Hello")

# 2. 응답 대기 (Blocking)
response = socket.recv()
print(f"[Client] Received: {response.decode()}")