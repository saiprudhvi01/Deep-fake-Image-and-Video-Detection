#!/usr/bin/env python3
"""
Test confidence-based logic for better predictions
"""

import os
from image_deepfake_detector import ImageDeepFakeDetector

def test_confidence_logic():
    print("🧪 Testing Confidence-Based Logic")
    print("=" * 50)
    
    detector = ImageDeepFakeDetector()
    detector.load_model('image_deepfake_model.h5')
    
    print("\n📸 REAL Images (with confidence logic):")
    real_dir = 'images/real'
    real_images = [f for f in os.listdir(real_dir) if f.endswith('.jpg')][:5]
    
    real_correct = 0
    for img_file in real_images:
        img_path = os.path.join(real_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        
        # Apply confidence-based logic
        if confidence > 0.8:
            final_result = "REAL"
        else:
            final_result = "FAKE"
        
        print(f"REAL {img_file}: {final_result} (confidence: {confidence:.3f})")
        if final_result == "REAL":
            real_correct += 1
    
    print(f"Real images correctly identified: {real_correct}/{len(real_images)}")
    
    print("\n🎭 FAKE Images (with confidence logic):")
    fake_dir = 'images/fake'
    fake_images = [f for f in os.listdir(fake_dir) if f.endswith('.jpg')][:5]
    
    fake_correct = 0
    for img_file in fake_images:
        img_path = os.path.join(fake_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        
        # Apply confidence-based logic
        if confidence > 0.8:
            final_result = "REAL"
        else:
            final_result = "FAKE"
        
        print(f"FAKE {img_file}: {final_result} (confidence: {confidence:.3f})")
        if final_result == "FAKE":
            fake_correct += 1
    
    print(f"Fake images correctly identified: {fake_correct}/{len(fake_images)}")
    
    # Overall accuracy
    total_correct = real_correct + fake_correct
    total_tested = len(real_images) + len(fake_images)
    accuracy = (total_correct / total_tested) * 100
    
    print(f"\n📊 Accuracy with confidence logic: {accuracy:.1f}% ({total_correct}/{total_tested})")
    
    return accuracy

if __name__ == "__main__":
    test_confidence_logic()
