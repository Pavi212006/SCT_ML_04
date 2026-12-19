"""Webcam hand-gesture recognition using MediaPipe hand landmarks.

Recognizes a small set of gestures from landmark geometry. This is a demo,
not a general-purpose sign-language recognizer.
"""
import cv2
import mediapipe as mp


def classify_gesture(landmarks, handedness):
    """Classify a single hand using normalized MediaPipe landmark positions."""
    points = landmarks.landmark
    wrist_y = points[0].y

    # For fingers other than the thumb, a fingertip above its PIP joint
    # indicates an extended finger in the usual upright-hand orientation.
    index_up = points[8].y < points[6].y
    middle_up = points[12].y < points[10].y
    ring_up = points[16].y < points[14].y
    pinky_up = points[20].y < points[18].y

    # Thumb extension depends on whether the detected hand is left or right.
    if handedness == "Right":
        thumb_up = points[4].x < points[3].x
    else:
        thumb_up = points[4].x > points[3].x

    extended = [thumb_up, index_up, middle_up, ring_up, pinky_up]
    count = sum(extended)

    if thumb_up and not any([index_up, middle_up, ring_up, pinky_up]) and points[4].y < wrist_y:
        return "Thumbs Up"
    if index_up and middle_up and not ring_up and not pinky_up:
        return "Victory"
    if count >= 4:
        return "Open Palm"
    if count == 0:
        return "Fist"
    return "Unknown"


def main():
    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Could not open the webcam. Check camera permissions and connection.")
        return

    try:
        with mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6,
        ) as hands:
            print("Hand Gesture Recognition")
            print("Show a hand to the camera. Press Q to quit.")

            while True:
                success, frame = camera.read()
                if not success:
                    print("Could not read a frame from the webcam.")
                    break

                frame = cv2.flip(frame, 1)
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                result = hands.process(rgb)
                label = "No hand detected"

                if result.multi_hand_landmarks:
                    hand_landmarks = result.multi_hand_landmarks[0]
                    handedness = "Right"
                    if result.multi_handedness:
                        handedness = result.multi_handedness[0].classification[0].label
                    label = classify_gesture(hand_landmarks, handedness)
                    mp_draw.draw_landmarks(
                        frame, hand_landmarks, mp_hands.HAND_CONNECTIONS
                    )

                cv2.putText(
                    frame, label, (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 220, 0), 2
                )
                cv2.imshow("Hand Gesture Recognition", frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
