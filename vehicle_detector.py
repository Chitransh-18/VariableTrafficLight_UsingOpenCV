import cv2
import numpy as np
from ultralytics import YOLO
import os
from pathlib import Path

class VehicleDetector:
    def __init__(self, model_path='yolov8n.pt'):
        """
        Initialize the vehicle detector with YOLO model
        """
        self.model = YOLO(model_path)
        # Vehicle classes in COCO dataset
        self.vehicle_classes = {
            2: 'car',
            3: 'motorcycle', 
            5: 'bus',
            7: 'truck'
        }
        
    def detect_vehicles(self, image_path):
        """
        Detect vehicles in an image and return results
        """
        # Load image
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Could not load image: {image_path}")
        
        # Run YOLO detection
        results = self.model(image)
        
        # Process results
        detections = []
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    # Get class ID and confidence
                    class_id = int(box.cls[0])
                    confidence = float(box.conf[0])
                    
                    # Check if it's a vehicle class
                    if class_id in self.vehicle_classes and confidence > 0.5:
                        # Get bounding box coordinates
                        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                        
                        detections.append({
                            'class': self.vehicle_classes[class_id],
                            'confidence': confidence,
                            'bbox': [int(x1), int(y1), int(x2), int(y2)]
                        })
        
        return image, detections
    
    def count_vehicles(self, detections):
        """
        Count different types of vehicles
        """
        counts = {
            'cars': 0,
            'bikes': 0,
            'buses': 0,
            'trucks': 0,
            'total': 0
        }
        
        for detection in detections:
            vehicle_type = detection['class']
            if vehicle_type == 'car':
                counts['cars'] += 1
            elif vehicle_type == 'motorcycle':
                counts['bikes'] += 1
            elif vehicle_type == 'bus':
                counts['buses'] += 1
            elif vehicle_type == 'truck':
                counts['trucks'] += 1
            counts['total'] += 1
        
        return counts
    
    def estimate_signal_timer(self, total_vehicles):
        """
        Estimate traffic signal timing based on vehicle count
        """
        if total_vehicles <= 8:
            level = 'light'
            duration = 30
            reason = 'Low traffic volume detected'
        elif total_vehicles <= 15:
            level = 'medium'
            duration = 45
            reason = 'Moderate traffic volume detected'
        else:
            level = 'heavy'
            duration = 60
            reason = 'Heavy traffic volume detected'
        
        return {
            'level': level,
            'green_light_duration': duration,
            'reason': reason
        }
    
    def draw_detections(self, image, detections):
        """
        Draw bounding boxes and labels on the image
        """
        for detection in detections:
            x1, y1, x2, y2 = detection['bbox']
            vehicle_type = detection['class']
            confidence = detection['confidence']
            
            # Draw bounding box
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            
            # Draw label
            label = f"{vehicle_type}: {confidence:.2f}"
            label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)[0]
            cv2.rectangle(image, (x1, y1 - label_size[1] - 10), 
                         (x1 + label_size[0], y1), (0, 255, 0), -1)
            cv2.putText(image, label, (x1, y1 - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
        
        return image
    
    def process_image(self, image_path, output_path=None):
        """
        Process a single image and return results
        """
        # Detect vehicles
        image, detections = self.detect_vehicles(image_path)
        
        # Count vehicles
        counts = self.count_vehicles(detections)
        traffic_plan = self.estimate_signal_timer(counts['total'])
        
        # Draw detections
        result_image = self.draw_detections(image.copy(), detections)
        
        # Add count information to image
        y_offset = 30
        for vehicle_type, count in counts.items():
            if vehicle_type != 'total':
                text = f"{vehicle_type.capitalize()}: {count}"
                cv2.putText(result_image, text, (10, y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
                y_offset += 30
        
        # Add total count
        cv2.putText(result_image, f"Total Vehicles: {counts['total']}", 
                   (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        y_offset += 40
        
        # Add traffic signal recommendation
        cv2.putText(result_image, f"Traffic Level: {traffic_plan['level'].capitalize()}", 
                   (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
        y_offset += 30
        cv2.putText(result_image, f"Suggested Green Time: {traffic_plan['green_light_duration']}s", 
                   (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
        
        # Save result if output path provided
        if output_path:
            cv2.imwrite(output_path, result_image)
        
        return result_image, counts, detections, traffic_plan

def main():
    """
    Main function to demonstrate vehicle detection
    """
    # Initialize detector
    detector = VehicleDetector()
    
    # Example usage
    image_path = "traffic_image.jpg"  # Replace with your image path
    
    if os.path.exists(image_path):
        print(f"Processing image: {image_path}")
        
        # Process image
        result_image, counts, detections, traffic_plan = detector.process_image(
            image_path, 
            output_path="result_with_detections.jpg"
        )
        
        # Print results
        print("\nVehicle Count Results:")
        print(f"Cars: {counts['cars']}")
        print(f"Bikes: {counts['bikes']}")
        print(f"Buses: {counts['buses']}")
        print(f"Trucks: {counts['trucks']}")
        print(f"Total: {counts['total']}")
        
        print("\nTraffic Signal Recommendation:")
        print(f"Level: {traffic_plan['level'].capitalize()} ({traffic_plan['reason']})")
        print(f"Suggested green time: {traffic_plan['green_light_duration']} seconds")
        
        print(f"\nResult saved as: result_with_detections.jpg")
        
    else:
        print(f"Image not found: {image_path}")
        print("Please place your traffic image in the project directory and update the image_path variable.")

if __name__ == "__main__":
    main()
