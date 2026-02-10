import tensorflow as tf
from image_deepfake_detector import ImageDeepFakeDetector
from deepfake_detector import DeepFakeDetector
import os
import datetime

def print_separator():
    print("=" * 60)

def print_header(title):
    print_separator()
    print(f" {title} ".center(58))
    print_separator()

# Generate accuracy report
print_header("DEEPFAKE DETECTION MODEL ACCURACY REPORT")
print(f"Report Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"TensorFlow Version: {tf.__version__}")
print_separator()

# Test image model accuracy
print("\nIMAGE MODEL ANALYSIS")
print_separator()
print("Model: image_deepfake_model.h5")
print("Architecture: MobileNetV2 with Transfer Learning")
print("Input Size: 128x128 pixels")
print_separator()

image_detector = ImageDeepFakeDetector(img_size=(128, 128))
image_detector.load_model('image_deepfake_model.h5')

# Test on classified images
real_dir = 'images/real'
fake_dir = 'images/fake'

image_correct = 0
image_total = 0
real_correct = 0
real_total = 0
fake_correct = 0
fake_total = 0

# Test real images
if os.path.exists(real_dir):
    real_files = [f for f in os.listdir(real_dir) if f.endswith('.jpg')][:50]
    print(f"\nTesting {len(real_files)} REAL images...")
    for file in real_files:
        try:
            result, confidence = image_detector.predict_image(os.path.join(real_dir, file))
            if result == "REAL":
                real_correct += 1
                image_correct += 1
            real_total += 1
            image_total += 1
        except Exception as e:
            print(f"Error processing {file}: {e}")

# Test fake images  
if os.path.exists(fake_dir):
    fake_files = [f for f in os.listdir(fake_dir) if f.endswith('.jpg')][:50]
    print(f"Testing {len(fake_files)} FAKE images...")
    for file in fake_files:
        try:
            result, confidence = image_detector.predict_image(os.path.join(fake_dir, file))
            if result == "FAKE":
                fake_correct += 1
                image_correct += 1
            fake_total += 1
            image_total += 1
        except Exception as e:
            print(f"Error processing {file}: {e}")

# Image model results
if image_total > 0:
    image_accuracy = (image_correct / image_total) * 100
    real_accuracy = (real_correct / real_total) * 100 if real_total > 0 else 0
    fake_accuracy = (fake_correct / fake_total) * 100 if fake_total > 0 else 0
    
    print_separator()
    print("IMAGE MODEL RESULTS:")
    print(f"Total Images Tested: {image_total}")
    print(f"Correct Predictions: {image_correct}")
    print(f"Overall Accuracy: {image_accuracy:.2f}%")
    print(f"Real Images: {real_total} tested, {real_correct} correct ({real_accuracy:.2f}%)")
    print(f"Fake Images: {fake_total} tested, {fake_correct} correct ({fake_accuracy:.2f}%)")
else:
    print("No test images found for image model")

# Test video model accuracy
print("\n" + "=" * 60)
print("VIDEO MODEL ANALYSIS")
print_separator()
print("Model: deepfake_model.h5")
print("Architecture: Custom CNN")
print("Note: Label swapping applied in application")
print_separator()

video_detector = DeepFakeDetector()
video_detector.load_model('deepfake_model.h5')

video_correct = 0
video_total = 0
real_correct = 0
real_total = 0
fake_correct = 0
fake_total = 0

# Test real videos
if os.path.exists('real'):
    real_videos = [f for f in os.listdir('real') if f.endswith('.mp4')][:20]
    print(f"\nTesting {len(real_videos)} REAL videos...")
    for file in real_videos:
        try:
            result, confidence = video_detector.predict_video(os.path.join('real', file))
            # Note: Video model has label swap applied
            if result == "FAKE":  # After swap, FAKE means original was REAL
                real_correct += 1
                video_correct += 1
            real_total += 1
            video_total += 1
        except Exception as e:
            print(f"Error processing {file}: {e}")

# Test fake videos
if os.path.exists('fake'):
    fake_videos = [f for f in os.listdir('fake') if f.endswith('.mp4')][:20]
    print(f"Testing {len(fake_videos)} FAKE videos...")
    for file in fake_videos:
        try:
            result, confidence = video_detector.predict_video(os.path.join('fake', file))
            # Note: Video model has label swap applied
            if result == "REAL":  # After swap, REAL means original was FAKE
                fake_correct += 1
                video_correct += 1
            fake_total += 1
            video_total += 1
        except Exception as e:
            print(f"Error processing {file}: {e}")

# Video model results
if video_total > 0:
    video_accuracy = (video_correct / video_total) * 100
    real_accuracy = (real_correct / real_total) * 100 if real_total > 0 else 0
    fake_accuracy = (fake_correct / fake_total) * 100 if fake_total > 0 else 0
    
    print_separator()
    print("VIDEO MODEL RESULTS:")
    print(f"Total Videos Tested: {video_total}")
    print(f"Correct Predictions: {video_correct}")
    print(f"Overall Accuracy: {video_accuracy:.2f}%")
    print(f"Real Videos: {real_total} tested, {real_correct} correct ({real_accuracy:.2f}%)")
    print(f"Fake Videos: {fake_total} tested, {fake_correct} correct ({fake_accuracy:.2f}%)")
else:
    print("No test videos found for video model")

# Final summary report
print_header("COMPREHENSIVE ACCURACY SUMMARY")
print(f"Image Model Performance: {image_accuracy:.2f}% ({image_correct}/{image_total})")
print(f"Video Model Performance: {video_accuracy:.2f}% ({video_correct}/{video_total})")

if image_total > 0 and video_total > 0:
    overall_correct = image_correct + video_correct
    overall_total = image_total + video_total
    overall_accuracy = (overall_correct / overall_total) * 100
    print(f"Combined System Accuracy: {overall_accuracy:.2f}% ({overall_correct}/{overall_total})")

print_separator()
print("MODEL DETAILS:")
print("• Image Model: No label swapping - direct predictions")
print("• Video Model: Label swapping applied in application")
print("• Both models use confidence threshold of 0.5")
print("• Image model uses MobileNetV2 transfer learning")
print("• Video model uses custom CNN architecture")
print_separator()
print("END OF REPORT")
