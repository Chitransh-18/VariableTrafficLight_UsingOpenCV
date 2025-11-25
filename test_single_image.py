import cv2
import os
from vehicle_detector import VehicleDetector

def test_single_image(image_path):
    """
    Test vehicle detection on a single image
    """
    # Check if image exists
    if not os.path.exists(image_path):
        print(f"❌ Image not found: {image_path}")
        print("Please check the file path and try again.")
        return
    
    print(f"🚗 Processing image: {image_path}")
    print("=" * 50)
    
    # Initialize detector
    detector = VehicleDetector()
    
    try:
        # Process the image
        result_image, counts, detections, traffic_plan = detector.process_image(
            image_path,
            output_path="detection_result.jpg"
        )
        
        # Display results
        print("✅ Detection Results:")
        print(f"   🚙 Cars: {counts['cars']}")
        print(f"   🏍️  Bikes: {counts['bikes']}")
        print(f"   🚌 Buses: {counts['buses']}")
        print(f"   🚛 Trucks: {counts['trucks']}")
        print(f"   📊 Total Vehicles: {counts['total']}")
        print("\n🚦 Traffic Signal Recommendation:")
        print(f"   Level: {traffic_plan['level'].capitalize()} ({traffic_plan['reason']})")
        print(f"   Suggested green time: {traffic_plan['green_light_duration']} seconds")
        
        print(f"\n📁 Result saved as: detection_result.jpg")
        print(f"🔍 Found {len(detections)} vehicle detections")
        
        # Show individual detections
        if detections:
            print("\n📋 Individual Detections:")
            for i, detection in enumerate(detections, 1):
                print(f"   {i}. {detection['class']} (confidence: {detection['confidence']:.2f})")
        
    except Exception as e:
        print(f"❌ Error processing image: {str(e)}")

def main():
    """
    Main function to get image path from user
    """
    print("🚗 Vehicle Detection - Single Image Test")
    print("=" * 50)
    
    # Get image path from user
    image_path = input("Enter the path to your traffic image: ").strip()
    
    # Remove quotes if user added them
    image_path = image_path.strip('"').strip("'")
    
    # Test the image
    test_single_image(image_path)

if __name__ == "__main__":
    main()


