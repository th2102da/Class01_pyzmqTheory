import zmq

context = zmq.Context()
socket = context.socket(zmq.SUB)
socket.connect("tcp://localhost:5555")

# [필터 설정] "Hello World2"로 시작하는 메시지만 받음
socket.setsockopt_string(zmq.SUBSCRIBE, "Hello World2")

print("--- [SUB 2] Hello World2 수신 대기 중 ---")

while True:
    message = socket.recv_string()
    print(f"[SUB 2 받기] {message}")