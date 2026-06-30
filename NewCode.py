import cv2
import mediapipe as mp

wCam,hCam = 720,640
cap = cv2.VideoCapture(0)
cap.set(3,wCam)
cap.set(4,hCam)

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(min_detection_confidence=0.8, min_tracking_confidence=0.5)
tipIds = [4, 8, 12, 16, 20]

def countFingers(image,hands_landmarks,handNo=0):
    if hands_landmarks:
        landmarks=hands_landmarks[handNo].landmark
        fingers=[]
        for id in tipIds:
            if landmarks[id].y < landmarks[id-2].y:
                fingers.append(1)
                print("Finger with id")
            else:
                fingers.append(0)
    landmarks=hands_landmarks[handNo].landmark
    print(landmarks)

def drawHandsLandmarks(image,hands_landmarks):
    if hands_landmarks:
        for landmarks in hands_landmarks:
            mp_drawing.draw_landmarks(image,landmarks,mp_hands.HAND_CONNECTIONS)
while True:
    success, image = cap.read()
    image = cv2.flip(image,1)
    #imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(image)
    hands_landmarks = results.multi_hand_landmarks
    drawHandsLandmarks(image, hands_landmarks)
    cv2.imshow("Media Controller", image)

    key = cv2.waitKey(1)
    if key == 32:
        break

cv2.destroyAllWindows()

