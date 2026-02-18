import cv2

# 1. VideoCapture 객체 생성
cap = cv2.VideoCapture(0)

# 2. 카메라 열림 확인
if not cap.isOpened():
    print("Camera open failed!")
    exit()

while True:
    # 3. 프레임 읽기
    ret, frame = cap.read()

    # 4. 읽기 실패 시 종료
    if not ret:
        print("Frame read failed!")
        break

    # 5. 화면 출력 (GUI)
    cv2.imshow('Camera Window', frame)

    # 6. 키 입력 대기 (1ms)
    if cv2.waitKey(1) == ord('q'):
        break

# 7. 자원 해제
cap.release()
cv2.destroyAllWindows()