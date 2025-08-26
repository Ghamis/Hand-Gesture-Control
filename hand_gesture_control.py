import cv2
import time
import os
from cvzone.HandTrackingModule import HandDetector
from datetime import datetime

# Initialize camera
cap = cv2.VideoCapture(0)

# Hand detector
detector = HandDetector(detectionCon=0.8, maxHands=1)

# Recording state
recording = False
paused = False
out = None

# Create output directories
os.makedirs("recordings", exist_ok=True)
os.makedirs("screenshots", exist_ok=True)

# Gesture cooldown
last_gesture_time = 0
cooldown = 2  # seconds

# Status message
status_message = ""
status_time = 0
status_duration = 2  # show message for 2 seconds

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hands, img = detector.findHands(frame)

    if hands:
        hand = hands[0]
        fingers = detector.fingersUp(hand)

        # Check if enough time has passed since last gesture
        if time.time() - last_gesture_time > cooldown:

            # ✊ Fist → Start/Stop Recording
            if fingers == [0, 0, 0, 0, 0]:
                if not recording:
                    fourcc = cv2.VideoWriter_fourcc(*'XVID')
                    filename = f"recordings/video_{int(time.time())}.avi"
                    out = cv2.VideoWriter(filename, fourcc, 20.0, (frame.shape[1], frame.shape[0]))
                    recording = True
                    paused = False
                    status_message = "🎥 Recording Started"
                else:
                    recording = False
                    if out:
                        out.release()
                    status_message = "🛑 Recording Stopped"
                    out = None
                last_gesture_time = time.time()
                status_time = time.time()

            # ✌️ Peace → Pause/Resume Recording
            elif fingers == [0, 1, 1, 0, 0]:
                if recording:
                    paused = not paused
                    if paused:
                        status_message = "⏸️ Recording Paused"
                    else:
                        status_message = "▶️ Recording Resumed"
                    last_gesture_time = time.time()
                    status_time = time.time()

            # 🖐️ Open Palm → Take Screenshot
            elif fingers == [1, 1, 1, 1, 1]:
                filename = f"screenshots/ss_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                cv2.imwrite(filename, frame)
                status_message = f"📸 Screenshot Saved"
                last_gesture_time = time.time()
                status_time = time.time()

    # Save video frames if recording and not paused
    if recording and not paused and out:
        out.write(frame)

    # Show current status (Recording/Paused/Stopped)
    if recording:
        if paused:
            cv2.putText(frame, "⏸️ Paused", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
        else:
            cv2.putText(frame, "● REC", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

    # Show status message for a few seconds
    if status_message and (time.time() - status_time < status_duration):
        cv2.putText(frame, status_message, (20, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Hand Gesture Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
if out:
    out.release()
cv2.destroyAllWindows()
