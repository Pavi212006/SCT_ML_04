# Hand Gesture Recognition

This project uses MediaPipe hand landmarks to identify hand gestures from a webcam feed. The program detects 21 hand landmarks and uses their positions to interpret supported gestures.

## Supported gestures

The current demo is configured to recognize gestures such as:

- Thumbs Up
- Victory
- Open Palm

## Requirements

- Python
- OpenCV
- MediaPipe

Install the dependencies:

```bash
python -m pip install opencv-python mediapipe
```

## Run

From the repository directory:

```bash
python SCT_04.py
```

Allow the application to access the webcam. A window should display the camera feed and the detected hand landmarks or gesture label.

## How it works

1. OpenCV reads frames from the webcam.
2. MediaPipe detects the hand and returns landmark coordinates.
3. The program uses the landmark positions to determine the configured gesture.
4. The detected result is drawn on the video frame.

## Notes

This is a webcam demonstration. Recognition depends on lighting, camera quality, hand position, and the gesture rules used in the implementation. The supported gestures and detection logic are determined by the source code.

