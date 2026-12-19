# Hand Gesture Recognition

This webcam demo uses MediaPipe to detect hand landmarks and OpenCV to display a gesture label.

## Supported gestures

- Thumbs Up
- Victory
- Open Palm
- Fist

Other hand positions are shown as Unknown.

## How it works

1. OpenCV captures frames from the webcam.
2. MediaPipe detects hand landmarks in each frame.
3. The program checks landmark positions to estimate which fingers are extended.
4. A small set of geometric rules maps the finger positions to a gesture label.

## Requirements

- Python 3.10+
- OpenCV
- MediaPipe

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python SCT_04.py
```

Allow webcam access and show one hand in front of the camera. Press Q to close the window.

## Limitations

This is a basic gesture demo, not a sign-language translation system. Recognition depends on hand orientation, lighting, camera position, and the landmark rules. It recognizes only the gestures listed above.
