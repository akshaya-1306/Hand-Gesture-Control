import cv2
import mediapipe as mp
import pyautogui

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
tip_ids = [4, 8, 12, 16, 20]

while True:
    success, img = cap.read()
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            lmList = []
            for id, lm in enumerate(handLms.landmark):
                h, w, _ = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append((cx, cy))

            fingers = []
            if lmList[tip_ids[0]][0] > lmList[tip_ids[0] - 1][0]:
                fingers.append(1)
            else:
                fingers.append(0)

            for id in range(1, 5):
                if lmList[tip_ids[id]][1] < lmList[tip_ids[id] - 2][1]:
                    fingers.append(1)
                else:
                    fingers.append(0)

            if fingers == [0, 1, 1, 0, 0]:
                pyautogui.press("up")
                print("Jump")
            elif fingers == [0, 0, 0, 1, 1]:
                pyautogui.press("down")
                print("Slide")
            elif fingers == [1, 1, 0, 0, 0]:
                pyautogui.press("right")
                print("Right")
            elif fingers == [0, 0, 1, 1, 0]:
                pyautogui.press("left")
                print("Left")

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Temple Run Controller", img)
    if cv2.waitKey(1) == ord('q'):
        break