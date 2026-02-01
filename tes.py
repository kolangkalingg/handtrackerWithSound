import cv2
import mediapipe as mp
import winsound
import time
import os

print("Start Hand Tracker")

# ====== AUDIO ======
AUDIO_PATH = "audio"

last_sound = ""
last_time = 0
DELAY = 3  # detik

def play_sound(filename):
    global last_sound, last_time
    now = time.time()
    if filename != last_sound and now - last_time > DELAY:
        winsound.PlaySound(
            os.path.join(AUDIO_PATH, filename),
            winsound.SND_FILENAME | winsound.SND_ASYNC
        )
        last_sound = filename
        last_time = now

# ====== MEDIAPIPE ======
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)
mp_draw = mp.solutions.drawing_utils

# ====== CAMERA ======
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Kamera tidak terbuka")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    finger = 0
    text = ""
    sound = ""

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
            lm = hand.landmark

            if lm[8].y < lm[6].y: finger += 1
            if lm[12].y < lm[10].y: finger += 1
            if lm[16].y < lm[14].y: finger += 1
            if lm[20].y < lm[18].y: finger += 1
            if lm[4].x < lm[3].x: finger += 1

    # ====== GESTURE MAP ======
    if finger == 5:
        text = "Hello"
        sound = "hello.wav"
    elif finger == 1:
        text = "My name is"
        sound = "myname.wav"
    elif finger == 0:
        text = "Risky"
        sound = "risky.wav"
    elif finger == 3:
        text = "Ramadani"
        sound = "ramadani.wav"
    elif finger == 4:
        text = "Nice to meet you"
        sound = "nicetomeetyou.wav"

    if sound:
        play_sound(sound)

    cv2.putText(
        frame,
        text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Hand Gesture Voice", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
