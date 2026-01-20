#!/bin/bash

# eNivaran Docker Deployment Script

set -e

echo "🚀 Building eNivaran Docker Image..."
docker-compose build

echo "🏃 Starting eNivaran Container..."
docker-compose up -d

echo "⏳ Waiting for application to start..."
sleep 10

echo "🔍 Checking container status..."
docker-compose ps

echo "🌐 Application should be available at: http://localhost:5000"
echo ""
echo "📊 To view logs: docker-compose logs -f"
echo "🛑 To stop: docker-compose down"
echo "🔄 To restart: docker-compose restart"
