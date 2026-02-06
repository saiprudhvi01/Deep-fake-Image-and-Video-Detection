# DeepFake Detection Model

A fast CNN+LSTM model for detecting deepfake videos.

## 🚀 Quick Start

### 1. Setup Environment
```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies (already done)
pip install -r requirements.txt
```

### 2. Train the Model
```bash
python deepfake_detector.py
```
This will:
- Load your video dataset from `fake/` and `real/` folders
- Train a CNN+LSTM model for 15 epochs
- Save the model as `deepfake_model.h5`
- Show training accuracy and evaluation metrics

### 3. Predict New Videos

#### Method 1: Command Line
```bash
python upload_and_predict.py path_to_your_video.mp4
```

#### Method 2: Python Script
```python
from deepfake_detector import DeepFakeDetector

# Load model
detector = DeepFakeDetector()
detector.load_model('deepfake_model.h5')

# Predict video
result, confidence = detector.predict_video('your_video.mp4')
print(f"Result: {result} (Confidence: {confidence:.2%})")
```

## 📊 Model Architecture

- **CNN Layers**: Extract spatial features from video frames
- **LSTM Layers**: Analyze temporal patterns across frames
- **Input**: 10 frames per video, resized to 64x64 pixels
- **Output**: Binary classification (FAKE/REAL)

## 🎯 Performance

Based on training with your dataset:
- Training samples: 78 videos
- Testing samples: 20 videos
- Accuracy: ~55% (can be improved with more data/epochs)

## 📁 Dataset Structure

```
fake_videos/
├── fake/
│   ├── 0000_fake.mp4
│   ├── 0001_fake.mp4
│   └── ...
└── real/
    ├── 0000.mp4
    ├── 0001.mp4
    └── ...
```

## ⚡ Fast Training Tips

The model is optimized for speed:
- Small image size (64x64) for faster processing
- Limited sequence length (10 frames)
- Efficient CNN+LSTM architecture
- Early stopping to prevent overtraining

## 🔧 Improve Accuracy

To get better results:
1. **More epochs**: Increase epochs in `deepfake_detector.py`
2. **More data**: Add more videos to your dataset
3. **Better preprocessing**: Enhance frame extraction
4. **Larger model**: Increase CNN/LSTM layers

## 🚨 Important Notes

- Model works best with videos similar to your training data
- Confidence scores indicate prediction certainty
- Always verify important results manually
- GPU acceleration would speed up training significantly

## 📞 Usage Example

```bash
# Test with a fake video
python upload_and_predict.py fake/0000_fake.mp4

# Test with a real video  
python upload_and_predict.py real/0000.mp4
```

The model will output:
- **RESULT**: FAKE or REAL
- **Confidence**: Percentage confidence in the prediction
