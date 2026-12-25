import cv2
import os
import shutil
import sys
import time

ASCII_CHARS = " .:-=+*#%@"

def frame_to_ascii(frame, max_w, max_h):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    aspect = h / w

    # Fit inside terminal width AND height (minus 1 row to prevent scrolling)
    new_w = max_w
    new_h = int(new_w * aspect * 0.5)
    if new_h > max_h - 1:
        new_h = max_h - 1
        new_w = int(new_h / (aspect * 0.5))

    resized = cv2.resize(gray, (max(1, new_w), max(1, new_h)))
    lines = [
        "".join(ASCII_CHARS[int(p) * len(ASCII_CHARS) // 256] for p in row)
        for row in resized
    ]
    return "\n".join(lines)

def play_ascii_video(video_path):
    os.system("")
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    frame_delay = 1.0 / fps

    sys.stdout.write("\033[?25l\033[2J")
    sys.stdout.flush()

    try:
        while cap.isOpened():
            start = time.time()
            ret, frame = cap.read()
            if not ret:
                break

            cols, rows = shutil.get_terminal_size()
            output = frame_to_ascii(frame, cols, rows)

            # Use synchronized output (\033[?2026h ... l) supported by Windows Terminal
            sys.stdout.write("\033[?2026h\033[H" + output + "\033[?2026l")
            sys.stdout.flush()

            sleep_time = frame_delay - (time.time() - start)
            if sleep_time > 0:
                time.sleep(sleep_time)
    finally:
        cap.release()
        sys.stdout.write("\033[?25h\n")
        sys.stdout.flush()

if __name__ == "__main__":
    play_ascii_video("video.mp4")