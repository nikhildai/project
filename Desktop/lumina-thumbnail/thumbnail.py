
import cv2

VIDEO_PATH = "sample.mp4"
OUTPUT_IMAGE = "thumbnail.jpg"
THUMBNAIL_SIZE = (256, 144)  # width x height

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    raise Exception("Cannot open video file")

total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
target_frame = total_frames // 2  # middle frame

cap.set(cv2.CAP_PROP_POS_FRAMES, target_frame)
success, frame = cap.read()

if success:
    thumbnail = cv2.resize(frame, THUMBNAIL_SIZE)
    cv2.imwrite(OUTPUT_IMAGE, thumbnail)
    print("Thumbnail created successfully")
else:
    print("Failed to read frame")

cap.release()
