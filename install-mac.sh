#!/bin/bash

# MotionCraft Installation Script for macOS
# Compatible with Apple Silicon (M1/M2/M3/M4) and Intel Macs

set -e

echo "🍎 MotionCraft macOS Installation Script"
echo "========================================"

# Check if we're on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ This script is designed for macOS. Please use the regular installation for other platforms."
    exit 1
fi

# Check if Python 3.9 is available
if ! command -v python3.9 &> /dev/null; then
    echo "❌ Python 3.9 is required but not found. Please install Python 3.9."
    exit 1
fi

# Check if Xcode Command Line Tools are installed
if ! command -v clang &> /dev/null; then
    echo "⚠️  Xcode Command Line Tools not found. Installing..."
    xcode-select --install
    echo "Please run this script again after Xcode Command Line Tools installation completes."
    exit 0
fi

echo "✅ Prerequisites check passed"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3.9 -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install PyTorch for Apple Silicon
echo "🔥 Installing PyTorch..."
pip install torch torchvision torchaudio

# Install mmcv
echo "📸 Installing mmcv..."
pip install "mmcv-full>=1.4.2,<=1.9.0"

# Install PyTorch3D dependencies
echo "🔧 Installing PyTorch3D dependencies..."
pip install fvcore iopath

# Clone and build PyTorch3D from source
echo "🏗️  Building PyTorch3D from source..."
if [ ! -d "pytorch3d" ]; then
    git clone https://github.com/facebookresearch/pytorch3d.git
fi

cd pytorch3d
MACOSX_DEPLOYMENT_TARGET=10.14 CC=clang CXX=clang++ pip install -e . --no-build-isolation
cd ..

# Install CLIP
echo "🤖 Installing CLIP..."
pip install git+https://github.com/openai/CLIP.git

# Install Mac-compatible requirements
echo "📋 Installing project requirements..."
pip install -r requirements-mac.txt

echo ""
echo "🎉 Installation completed!"
echo ""
echo "Next steps:"
echo "1. Download model checkpoints from: https://drive.google.com/drive/folders/1cY7JFtmqBEsI2R_UKcIzxcsLETw1OXwF"
echo "2. For 3D rendering, consider installing Mesa: brew install mesa"
echo "3. See MAC_SETUP.md for detailed usage instructions"
echo ""
echo "To activate the environment in the future, run:"
echo "source .venv/bin/activate"