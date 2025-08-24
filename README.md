# Python Motion Sensor
Motion detection system using Python and OpenCV library for real-time motion tracking through computer camera.

## Project Description
This motion sensor script detects movement in real-time using your computer's camera and highlights detected motion areas with bounding boxes. It uses OpenCV's advanced background subtraction algorithms to provide reliable motion detection with noise filtering.

## Features
- **Real-time motion detection** - Captures and analyzes video feed from your camera
- **Visual motion highlighting** - Draws green bounding boxes around moving objects
- **Dual display windows** - Shows both the main camera view and motion mask
- **Motion status indicators** - Clear on-screen alerts when motion is detected
- **Screenshot capture** - Save images when motion is detected
- **Background reset** - Adapt to lighting changes
- **Noise filtering** - Ignores small movements to reduce false positives
- **Timestamped logging** - Console output with motion start/stop times

## Requirements
- Python 3.x
- OpenCV library
- NumPy library
- Computer with camera/webcam

## Installation
1. Clone or download this repository
2. Install required dependencies:
```bash
pip install opencv-python numpy
```

## Usage
Run the motion sensor script:
```bash
python motion_sensor.py
```

### Controls
- **`q`** - Quit the program
- **`s`** - Save screenshot when motion is detected
- **`r`** - Reset background model (useful after lighting changes)

## How It Works
1. **Background Subtraction** - Uses MOG2 algorithm to learn the background
2. **Noise Reduction** - Applies morphological operations to clean up the detection
3. **Contour Detection** - Finds moving objects and filters by size
4. **Visual Overlay** - Draws bounding boxes and status information
5. **Real-time Processing** - Continuously analyzes video frames

## Configuration
You can adjust these parameters in the script:
- `min_contour_area` - Minimum size for motion detection (default: 500 pixels)
- Camera resolution - Currently set to 640x480
- Background subtractor sensitivity settings

## Troubleshooting
- **Camera not found**: Make sure your camera is connected and not being used by another application
- **Poor detection**: Try pressing `r` to reset the background model
- **Too sensitive**: Increase the `min_contour_area` value
- **Not sensitive enough**: Decrease the `min_contour_area` value

## Output
The program creates two windows:
- **Motion Sensor**: Main camera view with motion detection overlays
- **Foreground Mask**: Black and white view showing detected motion areas

Screenshots are automatically saved as `motion_capture_YYYYMMDD_HHMMSS.jpg` when using the save feature.
