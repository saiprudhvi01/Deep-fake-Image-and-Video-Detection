#!/usr/bin/env python3
"""
Test script to check image predictions and fix labeling issues
"""

import os
from image_deepfake_detector import ImageDeepFakeDetector

def test_predictions():
    print("🧪 Testing Image DeepFake Detection Model")
    print("=" * 50)
    
    # Load the detector
    detector = ImageDeepFakeDetector()
    detector.load_model('image_deepfake_model.h5')
    
    # Test with real images
    print("\n📸 Testing REAL images:")
    real_dir = 'images/real'
    real_images = [f for f in os.listdir(real_dir) if f.endswith('.jpg')][:5]
    
    real_correct = 0
    for img_file in real_images:
        img_path = os.path.join(real_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        print(f"REAL {img_file}: {result} ({confidence:.3f})")
        if result == "REAL":
            real_correct += 1
    
    print(f"Real images correctly identified: {real_correct}/{len(real_images)}")
    
    # Test with fake images
    print("\n🎭 Testing FAKE images:")
    fake_dir = 'images/fake'
    fake_images = [f for f in os.listdir(fake_dir) if f.endswith('.jpg')][:5]
    
    fake_correct = 0
    for img_file in fake_images:
        img_path = os.path.join(fake_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        print(f"FAKE {img_file}: {result} ({confidence:.3f})")
        if result == "FAKE":
            fake_correct += 1
    
    print(f"Fake images correctly identified: {fake_correct}/{len(fake_images)}")
    
    # Overall accuracy
    total_correct = real_correct + fake_correct
    total_tested = len(real_images) + len(fake_images)
    accuracy = (total_correct / total_tested) * 100
    
    print(f"\n📊 Overall accuracy: {accuracy:.1f}% ({total_correct}/{total_tested})")
    
    # Determine if we need label swapping
    if real_correct == 0 and fake_correct == len(fake_images):
        print("\n⚠️  Model is predicting everything as REAL!")
        print("🔧 Need to apply label swapping in the web app.")
        return "swap_needed"
    elif real_correct == len(real_images) and fake_correct == 0:
        print("\n⚠️  Model is predicting everything as FAKE!")
        print("🔧 Need to apply label swapping in the web app.")
        return "swap_needed"
    elif accuracy < 60:
        print(f"\n⚠️  Model accuracy is low: {accuracy:.1f}%")
        print("🔄 Consider retraining with more data.")
        return "retrain_needed"
    else:
        print(f"\n✅ Model is working well with {accuracy:.1f}% accuracy!")
        return "working_well"

if __name__ == "__main__":
    result = test_predictions()
    print(f"\n🎯 Recommendation: {result}")
