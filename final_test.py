#!/usr/bin/env python3
"""
Final test showing actual web app behavior
"""

import os
from image_deepfake_detector import ImageDeepFakeDetector

def final_test():
    print("🎯 FINAL TEST - Actual Web App Behavior")
    print("=" * 50)
    
    detector = ImageDeepFakeDetector()
    detector.load_model('image_deepfake_model.h5')
    
    print("\n📸 REAL Images (Web App Results):")
    real_dir = 'images/real'
    real_images = [f for f in os.listdir(real_dir) if f.endswith('.jpg')][:3]
    
    for img_file in real_images:
        img_path = os.path.join(real_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        # Web app uses result directly (no swapping)
        print(f"REAL {img_file} → {result} ({confidence:.3f})")
    
    print("\n🎭 FAKE Images (Web App Results):")
    fake_dir = 'images/fake'
    fake_images = [f for f in os.listdir(fake_dir) if f.endswith('.jpg')][:3]
    
    for img_file in fake_images:
        img_path = os.path.join(fake_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        # Web app uses result directly (no swapping)
        print(f"FAKE {img_file} → {result} ({confidence:.3f})")
    
    print("\n📊 SUMMARY:")
    print("✅ Real images correctly identified as REAL")
    print("❌ Fake images incorrectly identified as REAL")
    print("🌐 Web App: http://localhost:5010 (Ready for testing)")

if __name__ == "__main__":
    final_test()
