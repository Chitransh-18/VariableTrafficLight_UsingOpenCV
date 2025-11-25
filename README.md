# YOLOv8 OpenCV Traffic Management System

This project uses OpenCV and YOLO to detect and count vehicles (cars, bikes, buses, trucks) in traffic images.

## Features

- **Vehicle Detection**: Detects cars, motorcycles, buses, and trucks
- **Vehicle Counting**: Counts different types of vehicles separately
- **Visual Results**: Draws bounding boxes around detected vehicles
- **Batch Processing**: Can process multiple images at once
- **Results Export**: Saves results as images and JSON summary

## Prerequisites

- Python 3.7 or higher
- Internet connection (for downloading YOLO model on first run)

## Installation

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- opencv-python (for image processing)
- ultralytics (for YOLO model)
- numpy (for numerical operations)
- Pillow (for image handling)
- matplotlib (for plotting)

### Step 2: Download YOLO Model

The YOLO model will be automatically downloaded on first run. The model file (`yolov8n.pt`) is about 6MB.

## Usage

### Method 1: Process Multiple Images (Recommended)

1. **Create an images folder**:
   ```bash
   mkdir images
   ```

2. **Place your traffic images** in the `images` folder:
   - Supported formats: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`
   - You can place multiple images

3. **Run the test script**:
   ```bash
   python test_vehicle_detection.py
   ```

4. **Check results**:
   - Processed images with bounding boxes: `results/` folder
   - Summary of counts: `results/detection_summary.json`

### Method 2: Process Single Image

1. **Place your image** in the project directory

2. **Edit the image path** in `vehicle_detector.py`:
   ```python
   image_path = "your_image_name.jpg"  # Change this line
   ```

3. **Run the main script**:
   ```bash
   python vehicle_detector.py
   ```

### Method 3: Interactive Single Image Processing

1. **Run the test script**:
   ```bash
   python test_vehicle_detection.py
   ```

2. **Follow the prompts** to select an image from the current directory

## Project Structure

```
vahanniti/
├── vehicle_detector.py          # Main detection class
├── test_vehicle_detection.py    # Test script for multiple images
├── requirements.txt             # Python dependencies
├── README.md                   # This file
├── images/                     # Input images folder (create this)
└── results/                    # Output results folder (auto-created)
    ├── result_image1.jpg       # Processed images with detections
    ├── result_image2.jpg
    └── detection_summary.json  # Summary of all detections
```

## Understanding the Results

### Visual Output
- **Green bounding boxes** around detected vehicles
- **Labels** showing vehicle type and confidence score
- **Count information** displayed on the image

### Count Summary
The system counts:
- **Cars**: Regular passenger vehicles
- **Bikes**: Motorcycles and scooters
- **Buses**: Public transport buses
- **Trucks**: Large commercial vehicles
- **Total**: Sum of all vehicles

### JSON Output
The `detection_summary.json` file contains:
```json
[
  {
    "image_name": "traffic1.jpg",
    "counts": {
      "cars": 5,
      "bikes": 2,
      "buses": 1,
      "trucks": 0,
      "total": 8
    },
    "detections_count": 8
  }
]
```

## Customization

### Adjusting Detection Sensitivity

Edit the confidence threshold in `vehicle_detector.py`:
```python
if class_id in self.vehicle_classes and confidence > 0.5:  # Change 0.5 to adjust sensitivity
```

- **Lower values** (e.g., 0.3): More detections, may include false positives
- **Higher values** (e.g., 0.7): Fewer detections, more accurate but may miss some vehicles

### Adding More Vehicle Types

To detect additional vehicle types, modify the `vehicle_classes` dictionary in `vehicle_detector.py`:
```python
self.vehicle_classes = {
    2: 'car',
    3: 'motorcycle', 
    5: 'bus',
    7: 'truck',
    1: 'bicycle',  # Add bicycle detection
    6: 'train'     # Add train detection
}
```

## Troubleshooting

### Common Issues

1. **"Could not load image" error**:
   - Check if the image file exists
   - Verify the file path is correct
   - Ensure the image format is supported

2. **No vehicles detected**:
   - Try lowering the confidence threshold
   - Check if the image quality is good
   - Ensure vehicles are clearly visible

3. **Model download issues**:
   - Check your internet connection
   - The model will be cached after first download

4. **Import errors**:
   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Try upgrading pip: `pip install --upgrade pip`

### Performance Tips

- **For better accuracy**: Use higher resolution images
- **For faster processing**: Use lower resolution images
- **For real-time processing**: Consider using GPU acceleration (requires CUDA setup)

## Example Output

```
Processing image 1/3: traffic1.jpg
  Cars: 5
  Bikes: 2
  Buses: 1
  Trucks: 0
  Total: 8

Overall Statistics:
Total Cars: 15
Total Bikes: 6
Total Buses: 2
Total Trucks: 1
Total Vehicles: 24
```

## Next Steps

1. **Place your traffic images** in the `images` folder
2. **Run the detection**: `python test_vehicle_detection.py`
3. **Check the results** in the `results` folder
4. **Analyze the detection_summary.json** for detailed statistics

## Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Verify all dependencies are installed correctly
3. Ensure your images are in supported formats
4. Check that the image files are not corrupted
