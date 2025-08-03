import cv2
import mediapipe as mp
import serial
import time

def get_finger_states(landmarks):
    fingers = []
    tip_ids = [4, 8, 12, 16, 20]  # Thumb, Index, Middle, Ring, Pinky
    
    # Thumb
    if landmarks[tip_ids[0]].x < landmarks[tip_ids[0] - 1].x:  # Thumb closed
        fingers.append(1)  # Thumb is closed
    else:
        fingers.append(0)  # Thumb is open
    
    # Other fingers (not used in this example)
    for i in range(1, 5):
        if landmarks[tip_ids[i]].y < landmarks[tip_ids[i] - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)
    
    return fingers

def main():
    arduino = serial.Serial('COM3', 9600)  # Change COM port as needed
    time.sleep(2)  # Allow connection to establish
    
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
    mp_draw = mp.solutions.drawing_utils
    
    cap = cv2.VideoCapture(0)
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(frame_rgb)
        
        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
                finger_states = get_finger_states(hand_landmarks.landmark)
                
                # Check the thumb state and send command to Arduino
                if finger_states[0] == 1:  # Thumb closed
                    arduino.write(b'1')  # Send command to rotate servo
                    print("Thumb closed: Servo rotated.")
                else:
                    arduino.write(b'0')  # Send command to stop or close servo
                    print("Thumb open: Servo stopped.")
        
        cv2.imshow('Hand Tracking', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    arduino.close()

if _name_ == "_main_":
    main()
