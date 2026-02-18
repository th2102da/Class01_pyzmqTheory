import zmq
import time

context = zmq.Context()
socket = context.socket(zmq.PUB)
socket.bind("tcp://*:5555")

print("Publisher Started")

while True:
    # 토픽(Topic)과 메시지(Message)를 구분하여 전송
    topic = b"camera_data"
    msg = b"Frame Data 001"
    
    # send_multipart: 여러 프레임을 하나의 논리적 메시지로 묶어 전송
    print(f"[PUB] Sending: {msg}")
    socket.send_multipart([topic, msg])
    time.sleep(1)