# Python slim base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install ONLY runtime system dependencies (OpenCV / ML)
RUN apt-get update && apt-get install -y \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender1 \
    libgomp1 \
    libgtk2.0-0 \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY flask_app.py .
COPY pothole_detection.py .
COPY duplication_detection_code.py .

# Copy ML models
COPY Pothole-Detector.pt .
COPY pothole_detector_v1.onnx .

# Pre-download ML models for duplicate detection
RUN python -c "import torchvision.models as models; models.resnet50(weights='DEFAULT')"
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('paraphrase-MiniLM-L6-v2')"

# Copy static assets
COPY static/ static/
COPY templates/ templates/

# Copy environment + Firebase config (explicitly requested)
COPY .env .
COPY firebase-service-account.json .

# Create runtime directories
RUN mkdir -p uploads video_uploads processed_videos \
    && chmod -R 755 uploads video_uploads processed_videos

# Environment variables
ENV FLASK_APP=flask_app.py
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

# Expose Flask port
EXPOSE 5000

# Start Flask app
CMD ["python", "flask_app.py"]
