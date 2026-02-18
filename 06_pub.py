import zmq
import time

context = zmq.Context()
socket = context.socket(zmq.PUB)
socket.bind("tcp://*:5555")

print("--- [PUB] 메시지 발행 시작 ---")

while True:
    # 두 가지 메시지를 번갈아 가며 전송
    msg1 = "Hello World1 : 이것은 1번 메시지입니다."
    msg2 = "Hello World2 : 이것은 2번 메시지입니다."
    
    socket.send_string(msg1)
    print(f"[PUB 보내기] {msg1}")
    
    socket.send_string(msg2)
    print(f"[PUB 보내기] {msg2}")
    
    time.sleep(1)