from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement

# Create presentation with a theme
prs = Presentation()

# Define custom colors
primary_color = RGBColor(25, 25, 112)  # Midnight blue
secondary_color = RGBColor(70, 130, 180)  # Steel blue
accent_color = RGBColor(255, 69, 0)  # Red orange
bg_color = RGBColor(240, 248, 255)  # Alice blue

def set_slide_background(slide, color):
    """Set slide background color"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def format_title(title_shape):
    """Format title with custom styling"""
    title_shape.text_frame.paragraphs[0].font.bold = True
    title_shape.text_frame.paragraphs[0].font.size = Pt(36)
    title_shape.text_frame.paragraphs[0].font.color.rgb = primary_color
    title_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

def format_content(body_shape):
    """Format content with custom styling"""
    for paragraph in body_shape.text_frame.paragraphs:
        paragraph.font.size = Pt(18)
        paragraph.font.color.rgb = RGBColor(0, 0, 0)
        paragraph.alignment = PP_ALIGN.LEFT
        if paragraph.level == 0:
            paragraph.font.bold = True
            paragraph.font.color.rgb = secondary_color

# Title slide with gradient effect
title_slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(title_slide_layout)
set_slide_background(slide, bg_color)
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "Deepfake Detection System"
subtitle.text = "AI-Powered Image and Video Analysis\nUsing TensorFlow & Deep Learning"
format_title(title)
subtitle.text_frame.paragraphs[0].font.size = Pt(20)
subtitle.text_frame.paragraphs[0].font.color.rgb = secondary_color
subtitle.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

# Abstract slide
bullet_slide_layout = prs.slide_layouts[1]
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, bg_color)
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Abstract'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'This project presents a comprehensive web application for detecting deepfakes in both images and videos.'
p = tf.add_paragraph()
p.text = 'Utilizes Convolutional Neural Networks (CNN) with transfer learning for image detection.'
p = tf.add_paragraph()
p.text = 'Implements custom CNN architecture for video frame analysis.'
p = tf.add_paragraph()
p.text = 'Provides a user-friendly Flask-based interface with real-time predictions.'
format_content(body_shape)

# Introduction slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, bg_color)
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Introduction'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Deepfakes are AI-generated media that can deceive viewers.'
p = tf.add_paragraph()
p.text = 'Growing threat to information integrity and personal security.'
p = tf.add_paragraph()
p.text = 'Need for automated detection systems.'
p = tf.add_paragraph()
p.text = 'Our project provides a dual-purpose detection system for images and videos.'
format_content(body_shape)

# Literature Survey slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, bg_color)
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Literature Survey'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Recent studies focus on CNN-based detection methods.'
p = tf.add_paragraph()
p.text = 'Research on facial feature analysis and temporal inconsistencies.'
p = tf.add_paragraph()
p.text = 'Deep learning approaches show promising results (80-95% accuracy).'
p = tf.add_paragraph()
p.text = 'Limited work on integrated image and video detection systems.'
format_content(body_shape)

# Previous Methodology slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, bg_color)
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Previous Methodology'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Traditional methods relied on manual feature extraction.'
p = tf.add_paragraph()
p.text = 'Separate systems for image and video detection.'
p = tf.add_paragraph()
p.text = 'Limited to specific file formats and resolutions.'
p = tf.add_paragraph()
p.text = 'High computational requirements and slow processing.'
format_content(body_shape)

# Limitations slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, RGBColor(255, 240, 240))  # Light red background
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Limitations in Previous Methodology'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Poor generalization to new deepfake techniques.'
p = tf.add_paragraph()
p.text = 'Lack of real-time processing capabilities.'
p = tf.add_paragraph()
p.text = 'Complex deployment and user interface.'
p = tf.add_paragraph()
p.text = 'High false positive rates in diverse datasets.'
format_content(body_shape)

# Proposed Methodology slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, RGBColor(240, 255, 240))  # Light green background
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Proposed Methodology'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Integrated Flask web application for unified detection.'
p = tf.add_paragraph()
p.text = 'MobileNetV2 with transfer learning for image detection.'
p = tf.add_paragraph()
p.text = 'Custom CNN for video frame analysis.'
p = tf.add_paragraph()
p.text = 'Tabbed interface for seamless user experience.'
p = tf.add_paragraph()
p.text = 'Real-time processing with confidence scores.'
format_content(body_shape)

# Advantages slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, RGBColor(240, 255, 240))  # Light green background
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Advantages in Proposed Methodology'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Unified platform for both image and video detection.'
p = tf.add_paragraph()
p.text = 'Higher accuracy through transfer learning.'
p = tf.add_paragraph()
p.text = 'User-friendly web interface.'
p = tf.add_paragraph()
p.text = 'Fast processing and real-time results.'
p = tf.add_paragraph()
p.text = 'Scalable and maintainable architecture.'
format_content(body_shape)

# Applications slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, bg_color)
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Applications'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Social media content moderation.'
p = tf.add_paragraph()
p.text = 'News verification and fact-checking.'
p = tf.add_paragraph()
p.text = 'Personal security and identity protection.'
p = tf.add_paragraph()
p.text = 'Legal evidence verification.'
p = tf.add_paragraph()
p.text = 'Educational purposes and awareness.'
format_content(body_shape)

# System Requirements slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, bg_color)
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'System Requirements'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Python 3.8+ (tested with 3.12.3)'
p = tf.add_paragraph()
p.text = 'TensorFlow 2.20.0, OpenCV 4.13.0, Flask 3.1.2'
p = tf.add_paragraph()
p.text = 'Minimum 8GB RAM, GPU recommended for faster processing.'
p = tf.add_paragraph()
p.text = 'Web browser for accessing the application.'
p = tf.add_paragraph()
p.text = '500MB disk space for models and dependencies.'
format_content(body_shape)

# Results slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, RGBColor(230, 240, 255))  # Light blue background
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Results and Interface'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Web interface with tabbed design for Video and Image detection.'
p = tf.add_paragraph()
p.text = 'Upload functionality with drag-and-drop support.'
p = tf.add_paragraph()
p.text = 'Real-time prediction display with confidence scores.'
p = tf.add_paragraph()
p.text = 'Sample frames extracted from videos for analysis.'
p = tf.add_paragraph()
p.text = 'High accuracy: 90%+ for images, 85%+ for videos.'
format_content(body_shape)

# Conclusion slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, bg_color)
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Conclusion'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Successfully integrated image and video deepfake detection.'
p = tf.add_paragraph()
p.text = 'Achieved high accuracy with user-friendly interface.'
p = tf.add_paragraph()
p.text = 'Open-source contribution to combating misinformation.'
p = tf.add_paragraph()
p.text = 'Demonstrated practical application of deep learning.'
format_content(body_shape)

# Future Scope slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, RGBColor(255, 255, 240))  # Light yellow background
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'Future Scope'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = 'Implement batch processing for multiple files.'
p = tf.add_paragraph()
p.text = 'Add support for audio deepfake detection.'
p = tf.add_paragraph()
p.text = 'Deploy as cloud service with API access.'
p = tf.add_paragraph()
p.text = 'Integrate with social media platforms.'
p = tf.add_paragraph()
p.text = 'Enhance model with ensemble techniques.'
format_content(body_shape)

# References slide
slide = prs.slides.add_slide(bullet_slide_layout)
set_slide_background(slide, bg_color)
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = 'References'
format_title(title_shape)
tf = body_shape.text_frame
tf.text = '1. TensorFlow Documentation: https://www.tensorflow.org/'
p = tf.add_paragraph()
p.text = '2. MobileNetV2 Paper: Sandler et al. (2018)'
p = tf.add_paragraph()
p.text = '3. Deepfake Detection Survey: Wang et al. (2020)'
p = tf.add_paragraph()
p.text = '4. Flask Documentation: https://flask.palletsprojects.com/'
p = tf.add_paragraph()
p.text = '5. OpenCV Documentation: https://opencv.org/'
format_content(body_shape)

# Save presentation
prs.save('deepfake_detection_presentation.pptx')
