#!/usr/bin/env python3
"""
Fast training script for image deepfake detection
"""

import os
import time
from image_deepfake_detector import ImageDeepFakeDetector
from tensorflow.keras.optimizers import Adam

def main():
    print("🎯 Image DeepFake Detection - Fast Training")
    print("=" * 50)
    
    start_time = time.time()
    
    # Initialize detector
    detector = ImageDeepFakeDetector(img_size=(128, 128))
    
    # Build model
    print("🏗️  Building CNN model...")
    model = detector.build_model()
    model.summary()
    
    # Data directory
    data_dir = '/home/sai-prudhvi-bodempudi/Downloads/fake_videos/archive/real_and_fake_face'
    
    if not os.path.exists(data_dir):
        print(f"❌ Data directory not found: {data_dir}")
        return
    
    # Train model
    print("🚀 Starting training...")
    history = detector.train_model(
        data_dir=data_dir,
        epochs=20,  # Initial training
        batch_size=32
    )
    
    # Fine-tune: unfreeze the base model and train with lower learning rate
    print("🔧 Fine-tuning the model...")
    detector.model.layers[0].trainable = True  # Unfreeze the base model
    detector.model.compile(
        optimizer=Adam(learning_rate=0.0001),  # Lower learning rate for fine-tuning
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    
    history_fine = detector.train_model(
        data_dir=data_dir,
        epochs=10,  # Fine-tuning epochs
        batch_size=32
    )
    
    # Save model
    model_path = 'image_deepfake_model.h5'
    detector.save_model(model_path)
    
    # Test with some images
    print("\n🧪 Testing model with sample images...")
    
    fake_dir = os.path.join(data_dir, 'training_fake')
    real_dir = os.path.join(data_dir, 'training_real')
    
    # Test fake images
    fake_images = [f for f in os.listdir(fake_dir) if f.endswith('.jpg')][:3]
    for img_file in fake_images:
        img_path = os.path.join(fake_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        print(f"FAKE {img_file}: {result} ({confidence:.3f})")
    
    # Test real images
    real_images = [f for f in os.listdir(real_dir) if f.endswith('.jpg')][:3]
    for img_file in real_images:
        img_path = os.path.join(real_dir, img_file)
        result, confidence = detector.predict_image(img_path)
        print(f"REAL {img_file}: {result} ({confidence:.3f})")
    
    end_time = time.time()
    training_time = end_time - start_time
    
    print(f"\n✅ Training completed in {training_time/60:.1f} minutes!")
    print(f"📁 Model saved as: {model_path}")
    print(f"🎯 Ready for image prediction!")

if __name__ == "__main__":
    main()
