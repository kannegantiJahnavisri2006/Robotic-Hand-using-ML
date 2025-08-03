# Robotic-Hand-using-ML
Developed a robotic hand controlled by real-time gestures via webcam using OpenCV and Media Pipe.  Tracked knuckle points and translated them to Arduino-controlled robotic movements
 • The system uses OpenCV and MediaPipe in Python to perform real-time hand landmark detection
 from webcam input, processes finger states into a binary gesture code, and transmits this via USB serial
 communication (pySerial) to an Arduino Uno. .
 • The Arduino, programmed using the Servo.h library, interprets the binary input to control individual servo
 motors mounted on a 3D-printed robotic hand, replicating human gestures accurately using calibrated
 angular motion (50° for straight, 140° for bent)
 
