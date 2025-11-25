import os
import cv2
from vehicle_detector import VehicleDetector
import json
from pathlib import Path

def process_multiple_images(input_folder="images", output_folder="results"):
    """
    Process multiple images in a folder
    """
    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    
    # Initialize detector
    detector = VehicleDetector()
    
    # Get all image files
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
    image_files = []
    
    for ext in image_extensions:
        image_files.extend(Path(input_folder).glob(f"*{ext}"))
        image_files.extend(Path(input_folder).glob(f"*{ext.upper()}"))
    
    if not image_files:
        print(f"No images found in {input_folder} folder")
        print("Please create an 'images' folder and place your traffic images there.")
        return
    
    results_summary = []
    
    print(f"Found {len(image_files)} images to process...")
    
    for i, image_path in enumerate(image_files, 1):
        print(f"\nProcessing image {i}/{len(image_files)}: {image_path.name}")
        
        try:
            # Process image
            result_image, counts, detections, traffic_plan = detector.process_image(
                str(image_path),
                output_path=os.path.join(output_folder, f"result_{image_path.stem}.jpg")
            )
            
            # Store results
            result_data = {
                'image_name': image_path.name,
                'counts': counts,
                'detections_count': len(detections),
                'traffic_plan': traffic_plan
            }
            results_summary.append(result_data)
            
            # Print results for this image
            print(f"  Cars: {counts['cars']}")
            print(f"  Bikes: {counts['bikes']}")
            print(f"  Buses: {counts['buses']}")
            print(f"  Trucks: {counts['trucks']}")
            print(f"  Total: {counts['total']}")
            print(f"  Traffic Level: {traffic_plan['level'].capitalize()} ({traffic_plan['reason']})")
            print(f"  Suggested Green Time: {traffic_plan['green_light_duration']}s")
            
        except Exception as e:
            print(f"  Error processing {image_path.name}: {str(e)}")
            continue
    
    # Save summary to JSON
    summary_path = os.path.join(output_folder, "detection_summary.json")
    with open(summary_path, 'w') as f:
        json.dump(results_summary, f, indent=2)
    
    print(f"\nProcessing complete!")
    print(f"Results saved in '{output_folder}' folder")
    print(f"Summary saved as: {summary_path}")
    
    # Print overall statistics
    if results_summary:
        total_cars = sum(r['counts']['cars'] for r in results_summary)
        total_bikes = sum(r['counts']['bikes'] for r in results_summary)
        total_buses = sum(r['counts']['buses'] for r in results_summary)
        total_trucks = sum(r['counts']['trucks'] for r in results_summary)
        total_vehicles = sum(r['counts']['total'] for r in results_summary)
        
        print(f"\nOverall Statistics:")
        print(f"Total Cars: {total_cars}")
        print(f"Total Bikes: {total_bikes}")
        print(f"Total Buses: {total_buses}")
        print(f"Total Trucks: {total_trucks}")
        print(f"Total Vehicles: {total_vehicles}")

def process_single_image(image_path):
    """
    Process a single image
    """
    if not os.path.exists(image_path):
        print(f"Image not found: {image_path}")
        return
    
    detector = VehicleDetector()
    
    print(f"Processing image: {image_path}")
    
    try:
        result_image, counts, detections, traffic_plan = detector.process_image(
            image_path,
            output_path="single_result.jpg"
        )
        
        print(f"\nVehicle Count Results:")
        print(f"Cars: {counts['cars']}")
        print(f"Bikes: {counts['bikes']}")
        print(f"Buses: {counts['buses']}")
        print(f"Trucks: {counts['trucks']}")
        print(f"Total: {counts['total']}")
        print(f"Traffic Level: {traffic_plan['level'].capitalize()} ({traffic_plan['reason']})")
        print(f"Suggested Green Time: {traffic_plan['green_light_duration']} seconds")
        
        print(f"\nResult saved as: single_result.jpg")
        
    except Exception as e:
        print(f"Error processing image: {str(e)}")

def main():
    """
    Main function with options for processing
    """
    print("Vehicle Detection Test Script")
    print("=" * 40)
    
    # Check if images folder exists
    if os.path.exists("images"):
        print("Found 'images' folder. Processing all images...")
        process_multiple_images()
    else:
        print("No 'images' folder found.")
        print("Options:")
        print("1. Create an 'images' folder and place your traffic images there")
        print("2. Or specify a single image path below")
        
        # Try to find any image files in current directory
        image_files = []
        for ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']:
            image_files.extend(Path('.').glob(f"*{ext}"))
            image_files.extend(Path('.').glob(f"*{ext.upper()}"))
        
        if image_files:
            print(f"\nFound {len(image_files)} image(s) in current directory:")
            for i, img in enumerate(image_files, 1):
                print(f"{i}. {img.name}")
            
            choice = input(f"\nEnter image number to process (1-{len(image_files)}) or press Enter to skip: ")
            try:
                if choice.strip():
                    img_index = int(choice) - 1
                    if 0 <= img_index < len(image_files):
                        process_single_image(str(image_files[img_index]))
                    else:
                        print("Invalid choice.")
            except ValueError:
                print("Invalid input.")

if __name__ == "__main__":
    main()
