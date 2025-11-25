import sys
import os
from vehicle_detector import VehicleDetector

def quick_test(image_path):
    """
    Quick test with image path as command line argument
    """
    if not os.path.exists(image_path):
        print(f"❌ Image not found: {image_path}")
        return
    
    print(f"🚗 Processing: {image_path}")
    
    detector = VehicleDetector()
    result_image, counts, detections, traffic_plan = detector.process_image(
        image_path, 
        output_path="quick_result.jpg"
    )
    
    print("✅ Results:")
    print(f"   🚙 Cars: {counts['cars']}")
    print(f"   🏍️  Bikes: {counts['bikes']}")
    print(f"   🚌 Buses: {counts['buses']}")
    print(f"   🚛 Trucks: {counts['trucks']}")
    print(f"   📊 Total: {counts['total']}")
    print("   🚦 Traffic Signal Recommendation:")
    print(f"      Level: {traffic_plan['level'].capitalize()} ({traffic_plan['reason']})")
    print(f"      Suggested green time: {traffic_plan['green_light_duration']}s")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python quick_test.py <image_path>")
        print("Example: python quick_test.py traffic.jpg")
    else:
        quick_test(sys.argv[1])
