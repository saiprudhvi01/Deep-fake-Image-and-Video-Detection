from flask import Flask, request, render_template, flash, redirect, url_for
import os
import tempfile
from werkzeug.utils import secure_filename
from deepfake_detector import DeepFakeDetector
from image_deepfake_detector import ImageDeepFakeDetector
import cv2
import numpy as np
import base64
from io import BytesIO

app = Flask(__name__)
app.secret_key = 'deepfake_detection_secret_key'
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size

# Allowed video extensions
ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'wmv', 'flv'}

# Allowed image extensions
IMAGE_ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

# Initialize the detectors
video_detector = None
image_detector = None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def image_allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in IMAGE_ALLOWED_EXTENSIONS

def load_models():
    global video_detector, image_detector
    if video_detector is None:
        print("Loading video deepfake detection model...")
        video_detector = DeepFakeDetector()
        try:
            video_detector.load_model('deepfake_model.h5')
            print("Video model loaded successfully!")
        except Exception as e:
            print(f"Error loading video model: {e}")
            return False
    
    if image_detector is None:
        print("Loading image deepfake detection model...")
        image_detector = ImageDeepFakeDetector()
        try:
            image_detector.load_model('image_deepfake_model.h5')
            print("Image model loaded successfully!")
        except Exception as e:
            print(f"Error loading image model: {e}")
            return False
    
    return True

def extract_frames_for_display(video_path, num_frames=10):
    """Extract frames from video for display"""
    frames = []
    cap = cv2.VideoCapture(video_path)
    
    # Get total frame count
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    # Get frames evenly distributed throughout the video
    if total_frames > 0:
        frame_indices = np.linspace(0, total_frames - 1, num_frames, dtype=int)
        
        for frame_idx in frame_indices:
            cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
            ret, frame = cap.read()
            if ret:
                # Resize for display
                frame_resized = cv2.resize(frame, (200, 150))
                # Convert BGR to RGB
                frame_rgb = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB)
                frames.append(frame_rgb)
    
    cap.release()
    
    # If we couldn't get frames, add placeholder
    while len(frames) < num_frames:
        frames.append(np.zeros((150, 200, 3), dtype=np.uint8))
    
    return frames

def frames_to_base64(frames):
    """Convert frames to base64 for web display"""
    frame_b64s = []
    for i, frame in enumerate(frames):
        # Convert frame to PNG
        _, buffer = cv2.imencode('.png', cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))
        frame_b64 = base64.b64encode(buffer).decode('utf-8')
        frame_b64s.append(frame_b64)
    return frame_b64s

@app.route('/')
def index():
    return render_template('simple_index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    print("Upload route accessed")
    
    if 'file' not in request.files:
        flash('No file selected')
        return redirect(url_for('index'))
    
    file = request.files['file']
    
    if file.filename == '':
        flash('No file selected')
        return redirect(url_for('index'))
    
    if not allowed_file(file.filename):
        flash('Invalid file type. Please upload a video file (mp4, avi, mov, mkv, wmv, flv)')
        return redirect(url_for('index'))
    
    # Load model if not already loaded
    if not load_models():
        flash('Error loading the deepfake detection model. Please check if model file exists.')
        return redirect(url_for('index'))
    
    try:
        print("Processing file...")
        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
            file.save(tmp_file.name)
            temp_path = tmp_file.name
        
        print(f"File saved to: {temp_path}")
        
        # Extract frames for display
        flash('Extracting frames from video...')
        display_frames = extract_frames_for_display(temp_path, num_frames=10)
        frame_images = frames_to_base64(display_frames)
        
        # Make PURE model prediction with label swap
        flash('Analyzing video with AI model...')
        result, confidence = video_detector.predict_video(temp_path)
        
        # Swap the labels - if model says REAL, show FAKE, and vice versa
        if result == "REAL":
            result = "FAKE"
        else:
            result = "REAL"
        
        print(f"Swapped prediction result: {result}, confidence: {confidence}")
        
        # Clean up temporary file
        os.unlink(temp_path)
        
        # Determine result color and message
        if result == "FAKE":
            result_color = "danger"
            result_icon = "⚠️"
            message = f"This video appears to be FAKE (deepfake)"
        else:
            result_color = "success"
            result_icon = "✅"
            message = f"This video appears to be REAL"
        
        # Prepare frame data for template
        frame_data = []
        for i, frame_b64 in enumerate(frame_images):
            frame_data.append({
                'frame_number': i + 1,
                'image': frame_b64
            })
        
        return render_template('model_with_frames_result.html', 
                             result=result,
                             confidence=confidence,
                             result_color=result_color,
                             result_icon=result_icon,
                             message=message,
                             filename=filename,
                             frame_data=frame_data)
    
    except Exception as e:
        print(f"Error processing video: {e}")
        # Clean up temporary file if it exists
        if 'temp_path' in locals():
            try:
                os.unlink(temp_path)
            except:
                pass
        
        return redirect(url_for('index'))

@app.route('/upload_image', methods=['POST'])
def upload_image():
    print("Image upload route accessed")
    
    if 'file' not in request.files:
        flash('No file selected')
        return redirect(url_for('index'))
    
    file = request.files['file']
    
    if file.filename == '':
        flash('No file selected')
        return redirect(url_for('index'))
    
    if not image_allowed_file(file.filename):
        flash('Invalid file type. Please upload an image file (png, jpg, jpeg, gif, bmp)')
        return redirect(url_for('index'))
    
    # Load models if not already loaded
    if not load_models():
        flash('Error loading the deepfake detection models. Please check if model files exist.')
        return redirect(url_for('index'))
    
    try:
        print("Processing image...")
        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp_file:
            file.save(tmp_file.name)
            temp_path = tmp_file.name
        
        print(f"Image saved to: {temp_path}")
        
        # Make model prediction
        flash('Analyzing image with AI model...')
        result, confidence = image_detector.predict_image(temp_path)
        
        print(f"Prediction result: {result}, confidence: {confidence}")
        
        # Convert image to base64 for display
        img = cv2.imread(temp_path)
        _, buffer = cv2.imencode('.jpg', cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        img_b64 = base64.b64encode(buffer).decode('utf-8')
        
        # Clean up temporary file
        os.unlink(temp_path)
        
        # Determine result color and message
        if result == "FAKE":
            result_color = "danger"
            result_icon = "⚠️"
            message = f"This image appears to be FAKE (deepfake)"
        else:
            result_color = "success"
            result_icon = "✅"
            message = f"This image appears to be REAL"
        
        return render_template('image_result.html', 
                             result=result,
                             confidence=confidence,
                             result_color=result_color,
                             result_icon=result_icon,
                             message=message,
                             filename=filename,
                             image_data=img_b64)
    
    except Exception as e:
        print(f"Error processing image: {e}")
        # Clean up temporary file if it exists
        if 'temp_path' in locals():
            try:
                os.unlink(temp_path)
            except:
                pass
        
        flash(f'Error processing image: {str(e)}')
        return redirect(url_for('index'))

@app.route('/frames', methods=['POST'])
def show_frames():
    """Show extracted frames without prediction"""
    if 'file' not in request.files:
        flash('No file selected')
        return redirect(url_for('index'))
    
    file = request.files['file']
    
    if file.filename == '':
        flash('No file selected')
        return redirect(url_for('index'))
    
    if not allowed_file(file.filename):
        flash('Invalid file type. Please upload a video file (mp4, avi, mov, mkv, wmv, flv)')
        return redirect(url_for('index'))
    
    try:
        print("Extracting frames for display...")
        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
            file.save(tmp_file.name)
            temp_path = tmp_file.name
        
        print(f"File saved to: {temp_path}")
        
        # Extract frames for display
        flash('Extracting frames from video...')
        display_frames = extract_frames_for_display(temp_path, num_frames=10)
        frame_images = frames_to_base64(display_frames)
        
        # Clean up temporary file
        os.unlink(temp_path)
        
        # Prepare frame data for template
        frame_data = []
        for i, frame_b64 in enumerate(frame_images):
            frame_data.append({
                'frame_number': i + 1,
                'image': frame_b64
            })
        
        return render_template('frames_only.html', 
                             filename=filename,
                             frame_data=frame_data)
    
    except Exception as e:
        print(f"Error extracting frames: {e}")
        # Clean up temporary file if it exists
        if 'temp_path' in locals():
            try:
                os.unlink(temp_path)
            except:
                pass
        
        flash(f'Error extracting frames: {str(e)}')
        return redirect(url_for('index'))

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    print("Starting DeepFake Detection with Video and Image Analysis...")
    print("Please wait for the models to load...")
    
    # Pre-load the models
    if load_models():
        print("Models loaded successfully!")
        print("Starting web server...")
        print("Open your browser and go to: http://localhost:5009")
        app.run(debug=True, host='0.0.0.0', port=5009)
    else:
        print("Failed to load models. Please make sure 'deepfake_model.h5' and 'image_deepfake_model.h5' exist.")
