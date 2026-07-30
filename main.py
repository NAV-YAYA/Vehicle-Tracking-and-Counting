import cv2
import time
from ultralytics import YOLO

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Open video
cap = cv2.VideoCapture("videos/traffic.mp4")

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Video properties
frame_width = 960
frame_height = 540
fps = cap.get(cv2.CAP_PROP_FPS)

# Output video
out = cv2.VideoWriter(
    "output/tracked_output.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (frame_width, frame_height)
)

# Vehicle classes in COCO
vehicle_classes = [2, 3, 5, 7]  # Car, Motorcycle, Bus, Truck

# Counting line
line_y = 400

# Store counted vehicle IDs
counted_ids = set()

# FPS calculation
prev_time = 0

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.resize(frame, (frame_width, frame_height))

    # FPS
    current_time = time.time()
    fps_display = 1 / (current_time - prev_time) if prev_time else 0
    prev_time = current_time

    # Track vehicles
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        verbose=False
    )

    # Draw counting line
    cv2.line(frame, (0, line_y), (frame_width, line_y), (0, 0, 255), 3)

    if results[0].boxes.id is not None:

        boxes = results[0].boxes.xyxy.cpu().numpy()
        ids = results[0].boxes.id.cpu().numpy().astype(int)
        classes = results[0].boxes.cls.cpu().numpy().astype(int)

        for box, track_id, cls in zip(boxes, ids, classes):

            if cls not in vehicle_classes:
                continue

            x1, y1, x2, y2 = map(int, box)

            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            label = model.names[cls]

            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # Draw center point
            cv2.circle(frame, (cx, cy), 4, (255, 0, 0), -1)

            # Display vehicle ID
            cv2.putText(
                frame,
                f"{label} ID:{track_id}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

            # Count vehicle once
            if abs(cy - line_y) < 8:
                counted_ids.add(track_id)

    # Display vehicle count
    cv2.putText(
        frame,
        f"Vehicle Count: {len(counted_ids)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        3
    )

    # Display FPS
    cv2.putText(
        frame,
        f"FPS: {int(fps_display)}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 0),
        2
    )

    # Save frame
    out.write(frame)

    # Show frame
    cv2.imshow("Vehicle Tracking & Counting", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()

print("\nProcessing completed successfully!")
print("Output video saved as: output/tracked_output.mp4")
print(f"Total Vehicles Counted: {len(counted_ids)}")