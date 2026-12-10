# Python OpenCV Underwater Image Processing & OOP Labs

A modular computer vision and Object-Oriented Programming (OOP) repository built in **Python** using **OpenCV** and **NumPy**. The modules focus on underwater optical enhancement (channel-wise contrast stretching and RGB histogram equalization), interactive HSV color-space calibration, and contour-based target detection.

---

## Development Status

* **Project Stage:** **Active Development (Work in Progress).**
* **Current & Upcoming Modules:** Core underwater contrast normalization, histogram equalization, and HSV contour detection scripts are implemented. Ongoing work includes integrating **morphological noise filtering, multi-object contour counting, corner/feature detection (Shi-Tomasi), and modular OOP vision pipelines**.

---

## Repository Structure

```text
python-opencv-and-oop-labs/
├── underwater-vision/
│   ├── underwater_contrast_and_contour.py  # Float-safe BGR contrast stretching, HSV masking & contour detection
│   ├── rgb_histogram_equalization.py       # Channel-wise RGB histogram equalization & Matplotlib distribution plots
│   ├── realtime_hsv_tracker.py             # OOP real-time webcam HSV thresholding & trackbar calibration tool
│   ├── balik.jpeg                          # Underwater target test frame (green-channel dominant)
│   ├── overexpos.jpg                       # Overexposed underwater test frame for histogram equalization
│   └── 260.jpg                             # Low-contrast benthic underwater test frame
├── oop/                                    # Core Object-Oriented Programming class design exercises
└── README.md                               # Project documentation
```

---

## Computer Vision Pipeline Highlights

### 1. Underwater Contrast Stretching & Contour Detection (`underwater_contrast_and_contour.py`)
* **Channel Normalization:** Splits raw BGR underwater frames (`balik.jpeg`), casts pixel arrays to `float` to prevent `uint8` arithmetic overflow, and applies linear min-max contrast stretching across each color channel.
* **Target Isolation:** Combines HSV color-space thresholding with external contour extraction (`cv.findContours`, `CHAIN_APPROX_SIMPLE`) and area filtering (`contourArea > 1900`) to place bounding boxes on underwater targets.

### 2. Channel-Wise RGB Histogram Equalization (`rgb_histogram_equalization.py`)
* **Exposure & Contrast Recovery:** Applies independent histogram equalization (`cv.equalizeHist`) across R, G, and B channels on washed-out underwater imagery (`overexpos.jpg`) and plots pre/post intensity histograms via `Matplotlib`.

### 3. OOP Real-Time HSV Calibration Wrapper (`realtime_hsv_tracker.py`)
* **Modular Architecture:** Encapsulates live camera capture (`cv.VideoCapture`) and 6-parameter HSV trackbar controls inside a reusable `img_process` class for real-time binary mask tuning.

---

## Tech Stack

* **Language:** Python 3
* **Libraries:** OpenCV (`cv2`), NumPy, Matplotlib

---

## Author

**Mehmet Tosun**  
Electronics and Communications Engineering — Yıldız Technical University  
[LinkedIn](https://www.linkedin.com/in/mehmet-tosun-850849379)
