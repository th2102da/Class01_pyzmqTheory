import zmq

context = zmq.Context()
socket = context.socket(zmq.SUB)
socket.connect("tcp://localhost:5555")

# ★ 중요: 수신할 토픽 필터링 설정 (빈 문자열 b''은 모든 토픽 수신)
socket.setsockopt(zmq.SUBSCRIBE, b"camera_data")

print("Subscriber Started")

while True:
    # 토픽과 메시지를 분리하여 수신
    topic, msg = socket.recv_multipart()
    print(f"[SUB] Topic: {topic.decode()}, Msg: {msg.decode()}")