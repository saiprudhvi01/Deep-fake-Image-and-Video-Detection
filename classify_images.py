import os
import shutil
from image_deepfake_detector import ImageDeepFakeDetector

def main():
    # Initialize detector
    detector = ImageDeepFakeDetector()
    detector.load_model('image_deepfake_model.h5')
    
    # Directories
    archive_dir = 'archive'
    real_dir = 'images/real'
    fake_dir = 'images/fake'
    
    # Ensure destination directories exist
    os.makedirs(real_dir, exist_ok=True)
    os.makedirs(fake_dir, exist_ok=True)
    
    # Find all jpg files in archive
    image_count = 0
    for root, dirs, files in os.walk(archive_dir):
        for file in files:
            if file.lower().endswith('.jpg'):
                file_path = os.path.join(root, file)
                try:
                    pred, conf = detector.predict_image(file_path)
                    if pred == 'REAL':
                        dest = os.path.join(real_dir, file)
                    else:
                        dest = os.path.join(fake_dir, file)
                    shutil.move(file_path, dest)
                    image_count += 1
                    print(f"Moved {file} to {pred} (confidence: {conf:.4f})")
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")
    
    print(f"Processed {image_count} images.")

if __name__ == "__main__":
    main()
