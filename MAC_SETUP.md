# Mac Setup Guide for MotionCraft

This guide provides instructions for setting up MotionCraft on macOS, particularly Apple Silicon Macs (M1/M2/M3/M4).

## Prerequisites

- macOS with Apple Silicon (M1/M2/M3/M4) or Intel
- Python 3.9
- Xcode Command Line Tools
- Git

## Installation Steps

### 1. Install Xcode Command Line Tools

```bash
xcode-select --install
```

### 2. Clone Repository

```bash
git clone https://github.com/cure-lab/MotionCraft.git
cd MotionCraft
```

### 3. Create Virtual Environment

```bash
python3.9 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

#### Core Dependencies
```bash
pip install torch torchvision torchaudio
pip install mmcv-full>=1.4.2,<=1.9.0
```

#### PyTorch3D (Build from Source)
```bash
# Install dependencies
pip install fvcore iopath

# Build PyTorch3D from source
git clone https://github.com/facebookresearch/pytorch3d.git
cd pytorch3d
MACOSX_DEPLOYMENT_TARGET=10.14 CC=clang CXX=clang++ pip install -e . --no-build-isolation
cd ..
```

#### Install Project Requirements
```bash
pip install -r requirements-mac.txt
```

### 5. Install OpenGL for Rendering (Optional)

For 3D visualization, you may need Mesa:

```bash
brew install mesa
export PYOPENGL_PLATFORM=osmesa
```

## Common Issues and Solutions

### PyTorch3D Installation Failed
- Make sure Xcode Command Line Tools are installed
- Use the `--no-build-isolation` flag
- Ensure you're using Python 3.9

### OpenGL/OSMesa Issues
- Install Mesa: `brew install mesa`
- Set environment variable: `export PYOPENGL_PLATFORM=osmesa`
- Consider using headless rendering or cloud instances for full 3D capabilities

### Memory Issues
- Close other applications
- Consider using smaller batch sizes
- Use CPU-only mode if GPU memory is limited

## Running Inference

### Text-to-Motion
```bash
# Download model checkpoints first (see main README)
bash ./tools/visualize.sh
```

### Model Checkpoints
Download from: https://drive.google.com/drive/folders/1cY7JFtmqBEsI2R_UKcIzxcsLETw1OXwF

## Performance Notes

- Apple Silicon Macs support PyTorch MPS (Metal Performance Shaders) for GPU acceleration
- Some operations may be slower on CPU compared to CUDA systems
- Consider using cloud GPU instances for intensive training

## Troubleshooting

If you encounter import errors, install missing dependencies individually:

```bash
pip install <missing_package>
```

Common missing packages:
- `lmdb`
- `textgrid` 
- `pyarrow`
- `smplx`
- `fasttext-wheel`
- `IPython`
- `pyrender`
- `pickle5`

For issues, please check the main repository issues or create a new issue with your macOS version and error details.