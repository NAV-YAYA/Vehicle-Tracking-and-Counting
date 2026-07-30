# CITS6723
# Vehicle Tracking and Counting using YOLOv8 & ByteTrack

A Computer Vision project that performs **real-time vehicle detection, tracking, and counting** from traffic videos using **YOLOv8**, **ByteTrack**, and **OpenCV**.

The system detects vehicles, assigns each one a unique tracking ID, counts vehicles crossing a virtual line, displays the live count and FPS, and saves the processed video.

---

##  Features

- Real-time vehicle detection using YOLOv8
- Multi-object tracking with ByteTrack
- Unique ID assigned to each vehicle
- Automatic vehicle counting
- Live FPS display
- Bounding boxes with class labels
- Saves processed output video
- Supports Cars, Motorcycles, Buses, and Trucks

---

##  Project Structure

```
Vehicle-Tracking-and-Counting/
│
├── videos/
│   └── traffic.mp4
│
├── output/
│   └── tracked_output.mp4
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

##  Technologies Used

- Python
- OpenCV
- Ultralytics YOLOv8
- ByteTrack
- NumPy

---

##  Input

Place any traffic video inside the **videos** folder.

Example:

```
videos/traffic.mp4
```

---

##  Installation

Clone the repository:

```bash
git clone https://https://github.com/NAV-YAYA/Vehicle-Tracking-and-Counting.git
```

Move into the project directory:

```bash
cd Vehicle-Tracking-and-Counting
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

##  Run the Project

```bash
python main.py
```

The program will:

- Load the traffic video
- Detect vehicles
- Track each vehicle using ByteTrack
- Count vehicles crossing the counting line
- Display FPS
- Save the processed video

---

##  Vehicle Classes

The system detects and tracks:

-  Car
-  Motorcycle
-  Bus
-  Truck

---

##  Features Implemented

✔ Vehicle Detection

✔ Vehicle Tracking

✔ Vehicle Counting

✔ Unique Tracking IDs

✔ FPS Display

✔ Output Video Saving

---

##  Output

The processed video is automatically saved as:

```
output/tracked_output.mp4
```

The output video contains:

- Bounding boxes
- Vehicle IDs
- Counting line
- Vehicle count
- FPS

---

##  Workflow

```
Traffic Video
      │
      ▼
YOLOv8 Vehicle Detection
      │
      ▼
ByteTrack Multi-Object Tracking
      │
      ▼
Vehicle ID Assignment
      │
      ▼
Vehicle Counting
      │
      ▼
Processed Output Video
```

---

##  Requirements

```
ultralytics
opencv-python
numpy
```

Install using:

```bash
pip install -r requirements.txt
```

---

##  Future Improvements

- Vehicle speed estimation
- Lane-wise vehicle counting
- Traffic density analysis
- Vehicle type statistics
- Automatic number plate recognition (ANPR)
- Real-time webcam support
- Traffic violation detection
- Streamlit web application

---

##  Author

**Navya Awasthi**

B.Tech Computer Science Engineering

---

## ⭐ If you found this project useful, consider giving it a star!