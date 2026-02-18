import zmq

context = zmq.Context()
socket = context.socket(zmq.SUB)
socket.connect("tcp://localhost:5555")

# [필터 설정] "Hello World1"로 시작하는 메시지만 받음
socket.setsockopt_string(zmq.SUBSCRIBE, "Hello World1")

print("--- [SUB 1] Hello World1 수신 대기 중 ---")

while True:
    message = socket.recv_string()
    print(f"[SUB 1 받기] {message}")