# main.py
import cv2
import time
import json
import os
from ultralytics import YOLO

# ---------------- CONFIG ---------------- #
RECORD_DURATION = 40        
CONFIDENCE_THRESHOLD = 0.8
CAPTURE_DIR = "captures"
LOG_DIR = "logs"
# --------------------------------------- #

os.makedirs(CAPTURE_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera not accessible")
    exit()

start_time = time.time()
object_log = {}  # {object_name: timestamp}

print("Recording started...")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    current_time = time.time()
    elapsed_time = int(current_time - start_time)

    if elapsed_time >= RECORD_DURATION:
        break

    results = model(frame, stream=True)

    for result in results:
        for box in result.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])

            if conf < CONFIDENCE_THRESHOLD:
                continue

            label = model.names[cls_id]

            # FIRST TIME APPEARANCE
            if label not in object_log:
                object_log[label] = elapsed_time

                # Bounding box coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cropped_object = frame[y1:y2, x1:x2]

                if cropped_object.size > 0:
                    filename = f"{label}_{elapsed_time:02d}s.jpg"
                    filepath = os.path.join(CAPTURE_DIR, filename)
                    cv2.imwrite(filepath, cropped_object)
                    print(f"[CAPTURED] {label} at {elapsed_time}s")

    annotated_frame = result.plot()
    cv2.imshow("Timed Object Recorder", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Save log file
with open(os.path.join(LOG_DIR, "object_log.json"), "w") as f:
    json.dump(object_log, f, indent=4)

print("\nRecording finished.")
print("Summary:")
for obj, t in object_log.items():
    print(f"- {obj} (first seen at {t}s)")
