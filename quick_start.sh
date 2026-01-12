#!/bin/bash

# Viral TikTok Trend Generator - Quick Start Script

echo "🎬 Viral TikTok Trend Generator - Quick Start"
echo "=============================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"
echo ""

# Check for .env file
if [ ! -f .env ]; then
    echo "⚙️  Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created"
    echo ""
    echo "📝 IMPORTANT: Edit .env file and add your API keys:"
    echo "   - ANTHROPIC_API_KEY"
    echo "   - HIGGSFIELD_API_KEY"
    echo ""
    echo "Press any key after you've added your API keys..."
    read -n 1
else
    echo "✅ .env file exists"
fi

echo ""

# Create output directory
mkdir -p generated_images
echo "✅ Output directory created: generated_images/"
echo ""

# Run example
echo "🚀 Running example usage..."
echo ""
python3 example_usage.py

echo ""
echo "=============================================="
echo "✨ Setup complete! You're ready to go!"
echo "=============================================="
echo ""
echo "Next steps:"
echo ""
echo "1. 🌐 Web Interface (Recommended):"
echo "   streamlit run app.py"
echo ""
echo "2. 💻 Command Line:"
echo "   python3 main.py image1.jpg image2.jpg image3.jpg"
echo ""
echo "3. 🔍 Mock Mode (Test without API):"
echo "   python3 main.py image1.jpg image2.jpg --mock"
echo ""
echo "🎉 Happy viral content creation!"
echo ""
