# eNivaran Docker Deployment Guide

This guide provides comprehensive instructions for deploying the eNivaran application using Docker and Docker Compose.

## 🏗️ Architecture Overview

The eNivaran application is containerized with the following components:

- **Base Image**: Python 3.11 slim
- **Application**: Flask web application with ML capabilities
- **Databases**: SQLite (persistent via volumes)
- **External Services**: Firebase, Google Gemini AI
- **ML Models**: ONNX and PyTorch models for pothole detection

## 📋 Prerequisites

- **Docker**: Version 20.10 or later
- **Docker Compose**: Version 2.0 or later
- **System Resources**:
  - Minimum 4GB RAM
  - At least 10GB free disk space
  - Multi-core CPU recommended for ML inference

### Installing Docker

#### Windows
1. Download Docker Desktop from https://www.docker.com/products/docker-desktop
2. Install and start Docker Desktop
3. Ensure WSL 2 is enabled

#### Linux
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install docker.io docker-compose
sudo systemctl start docker
sudo systemctl enable docker

# Add user to docker group
sudo usermod -aG docker $USER
```

#### macOS
1. Download Docker Desktop from https://www.docker.com/products/docker-desktop
2. Install and start Docker Desktop

## 🚀 Quick Start

### Method 1: Automated Deployment
```bash
# Make script executable (Linux/macOS)
chmod +x docker-run.sh

# Run deployment
./docker-run.sh
```

### Method 2: Manual Deployment
```bash
# Build and start
docker-compose up --build -d

# View logs
docker-compose logs -f
```

### Method 3: Step-by-Step
```bash
# 1. Build the image
docker-compose build

# 2. Start the container
docker-compose up -d

# 3. Check status
docker-compose ps
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
FLASK_SECRET_KEY=your_secure_random_secret_key
FIREBASE_DATABASE_URL=https://your-project.firebaseio.com
GOOGLE_CLIENT_ID=your_google_oauth_client_id
GOOGLE_CLIENT_SECRET=your_google_oauth_client_secret
```

### Firebase Setup

1. **Service Account Key**:
   - Download `firebase-service-account.json` from Firebase Console
   - Place it in the project root directory

2. **Realtime Database**:
   - Enable Realtime Database in Firebase Console
   - Configure security rules for chat functionality

## 📁 Volume Management

The Docker setup uses persistent volumes for data that needs to survive container restarts:

### Database Volumes
- `./enivaran.db` - Main application database
- `./users.db` - User authentication database
- `./complaints.db` - Complaints and feedback database
- `./pothole_data.db` - Pothole detection statistics

### File Storage Volumes
- `./uploads/` - User uploaded images and files
- `./video_uploads/` - Video files for processing
- `./processed_videos/` - Processed video outputs

### Log Volumes
- `./enivaran.log` - Application logs
- `./pothole_detector.log` - ML model logs

## 🔍 Monitoring and Debugging

### Viewing Logs
```bash
# View all logs
docker-compose logs

# Follow logs in real-time
docker-compose logs -f

# View specific service logs
docker-compose logs enivaran

# View last 100 lines
docker-compose logs --tail=100
```

### Container Status
```bash
# Check running containers
docker-compose ps

# Check resource usage
docker stats
```

### Accessing Container Shell
```bash
# Access running container
docker-compose exec enivaran bash

# Run commands in container
docker-compose exec enivaran python -c "import torch; print('PyTorch working')"
```

## 🛠️ Troubleshooting

### Common Issues

#### 1. Build Failures
**Symptoms**: `docker-compose build` fails

**Solutions**:
```bash
# Clear build cache
docker system prune -f

# Rebuild without cache
docker-compose build --no-cache

# Check available disk space
df -h
```

#### 2. Memory Issues
**Symptoms**: Container exits with memory errors

**Solutions**:
- Increase Docker Desktop memory allocation to 4GB+
- Close other applications
- Use smaller batch sizes in ML processing

#### 3. Port Conflicts
**Symptoms**: Port 5000 already in use

**Solutions**:
```bash
# Change port mapping in docker-compose.yml
ports:
  - "5001:5000"  # Use port 5001 instead

# Find process using port 5000
netstat -tulpn | grep :5000
```

#### 4. Database Issues
**Symptoms**: Application can't access databases

**Solutions**:
```bash
# Check volume permissions
ls -la *.db

# Reset databases
docker-compose down -v
docker-compose up --build -d
```

#### 5. ML Model Loading Issues
**Symptoms**: Pothole detection fails

**Solutions**:
- Ensure model files are present: `Pothole-Detector.pt`, `pothole_detector_v1.onnx`
- Check available RAM (minimum 4GB required)
- Verify ONNX Runtime installation

### Performance Optimization

#### Memory Usage
```yaml
# In docker-compose.yml, add memory limits
services:
  enivaran:
    deploy:
      resources:
        limits:
          memory: 4G
        reservations:
          memory: 2G
```

#### GPU Support (Optional)
For GPU acceleration, modify docker-compose.yml:
```yaml
services:
  enivaran:
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]
```

## 🔄 Updates and Maintenance

### Updating the Application
```bash
# Pull latest changes
git pull

# Rebuild and restart
docker-compose down
docker-compose up --build -d
```

### Backup Important Data
```bash
# Create backup directory
mkdir backup

# Copy databases
cp *.db backup/

# Copy uploads
cp -r uploads backup/
cp -r processed_videos backup/
```

### Cleaning Up
```bash
# Stop and remove containers
docker-compose down

# Remove images
docker-compose down --rmi all

# Remove volumes (WARNING: deletes all data)
docker-compose down -v

# System cleanup
docker system prune -f
```

## 📊 Resource Requirements

### Minimum Requirements
- **CPU**: 2 cores
- **RAM**: 4GB
- **Storage**: 10GB
- **Network**: Stable internet for external APIs

### Recommended Requirements
- **CPU**: 4+ cores
- **RAM**: 8GB+
- **Storage**: 50GB SSD
- **GPU**: NVIDIA GPU (optional, for faster ML inference)

## 🔐 Security Considerations

### Production Deployment
1. **Environment Variables**: Never commit secrets to version control
2. **Network Security**: Use reverse proxy (nginx) in production
3. **Database Security**: Regularly backup databases
4. **Updates**: Keep base images and dependencies updated
5. **Monitoring**: Implement proper logging and monitoring

### Sample Production docker-compose.yml
```yaml
version: '3.8'
services:
  enivaran:
    build: .
    restart: unless-stopped
    environment:
      - FLASK_ENV=production
    env_file:
      - .env
    volumes:
      - ./data:/app/data
    networks:
      - app-network

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - enivaran
    networks:
      - app-network
```

## 📞 Support

For issues specific to Docker deployment:

1. Check this documentation
2. Review Docker and container logs
3. Verify system resource availability
4. Test with the troubleshooting commands above

For application-specific issues, refer to the main README.md file.
