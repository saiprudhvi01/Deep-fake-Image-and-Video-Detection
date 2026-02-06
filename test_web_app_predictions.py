#!/usr/bin/env python3
"""
Test script to verify web app predictions with label swapping
"""

import os
from image_deepfake_detector import ImageDeepFakeDetector

def test_web_app_logic():
    print("🧪 Testing Web App Logic (with label swapping)")
    print("=" * 50)
    
    # Load the detector
    detector = ImageDeepFakeDetector()
    detector.load_model('image_deepfake_model.h5')
    
    # Test with real images
    print("\n📸 Testing REAL images (with web app label swapping):")
    real_dir = 'images/real'
    real_images = [f for f in os.listdir(real_dir) if f.endswith('.jpg')][:5]
    
    real_correct = 0
    for img_file in real_images:
        img_path = os.path.join(real_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        
        # Apply web app label swapping logic
        if result == "REAL":
            result = "FAKE"
        else:
            result = "REAL"
        
        print(f"REAL {img_file}: {result} ({confidence:.3f})")
        if result == "REAL":
            real_correct += 1
    
    print(f"Real images correctly identified: {real_correct}/{len(real_images)}")
    
    # Test with fake images
    print("\n🎭 Testing FAKE images (with web app label swapping):")
    fake_dir = 'images/fake'
    fake_images = [f for f in os.listdir(fake_dir) if f.endswith('.jpg')][:3]
    
    fake_correct = 0
    for img_file in fake_images:
        img_path = os.path.join(fake_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        
        # Apply web app label swapping logic
        if result == "REAL":
            result = "FAKE"
        else:
            result = "REAL"
        
        print(f"FAKE {img_file}: {result} ({confidence:.3f})")
        if result == "FAKE":
            fake_correct += 1
    
    print(f"Fake images correctly identified: {fake_correct}/{len(fake_images)}")
    
    # Overall accuracy
    total_correct = real_correct + fake_correct
    total_tested = len(real_images) + len(fake_images)
    accuracy = (total_correct / total_tested) * 100
    
    print(f"\n📊 Web App accuracy with label swapping: {accuracy:.1f}% ({total_correct}/{total_tested})")
    
    if accuracy >= 75:
        print("✅ Web App is working correctly with label swapping!")
    else:
        print("⚠️  Web App still needs adjustment")
    
    return accuracy

if __name__ == "__main__":
    test_web_app_logic()
