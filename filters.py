import sys
import cv2
import numpy as np

# s / t / l turn a filter on or off, r resets everything, q quits
state = {'s': False, 't': False, 'l': False}


def zoom(frame, factor=2):
    # crop the middle and resize it back, so the window doesn't get 4x bigger like before
    h, w = frame.shape[:2]
    ch, cw = int(h / factor), int(w / factor)
    y, x = (h - ch) // 2, (w - cw) // 2
    return cv2.resize(frame[y:y + ch, x:x + cw], (w, h))


def shift(frame, dx=-100, dy=65):
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(frame, M, (frame.shape[1], frame.shape[0]))


def mirror(frame):
    return cv2.flip(frame, 1)


def apply_filters(frame, state):
    if state['s']:
        frame = zoom(frame)
    if state['t']:
        frame = shift(frame)
    if state['l']:
        frame = mirror(frame)
    return frame


def handle_key(state, key):
    key = key.lower()  # before it only worked with capital letters
    if key == 'r':
        for k in state:
            state[k] = False
    elif key in state:
        state[key] = not state[key]
    return state


def main(source=0):
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        print("couldn't open the camera/video:", source)
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print('no more frames')
            break

        frame = apply_filters(frame, state)
        cv2.putText(frame, 'S zoom  T shift  L mirror  R reset  Q quit', (10, 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        cv2.imshow('Video Feed', frame)

        key = cv2.waitKey(10) & 0xFF
        if key == 255:  # nothing pressed
            continue
        if chr(key).lower() == 'q':
            break
        handle_key(state, chr(key))

    cap.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    # python filters.py            -> webcam
    # python filters.py video.mp4  -> video file
    src = sys.argv[1] if len(sys.argv) > 1 else 0
    if isinstance(src, str) and src.isdigit():
        src = int(src)
    main(src)
