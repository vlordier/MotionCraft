#!/usr/bin/env python3
"""
Fix device selection for Mac compatibility
Patches hardcoded CUDA references to work with CPU/MPS
"""

import os
import torch

def patch_diffusion_architecture():
    """Patch the diffusion architecture to use appropriate device"""
    
    file_path = "mogen/models/architectures/diffusion_architecture.py"
    if not os.path.exists(file_path):
        print(f"❌ {file_path} not found")
        return False
    
    # Read the file
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Check if already patched
    if 'device="cuda"' in content:
        print("🔧 Patching diffusion_architecture.py for Mac compatibility...")
        
        # Replace hardcoded CUDA device with smart device selection
        device_selection = '''# Smart device selection for Mac compatibility
        if torch.backends.mps.is_available():
            device = "mps"
        elif torch.cuda.is_available():
            device = "cuda"
        else:
            device = "cpu"
        self.smplx_fk = SMPLX_Skeleton(device=device, batch=256*196)'''
        
        content = content.replace(
            'self.smplx_fk = SMPLX_Skeleton(device="cuda", batch=256*196)',
            device_selection
        )
        
        # Write back
        with open(file_path, 'w') as f:
            f.write(content)
        
        print(f"✅ Patched {file_path}")
        return True
    else:
        print(f"✅ {file_path} already patched or doesn't need patching")
        return True

def patch_vis_file_device():
    """Patch vis.py to handle device selection better"""
    
    file_path = "mogen/models/utils/vis.py"
    if not os.path.exists(file_path):
        print(f"❌ {file_path} not found")
        return False
    
    # Read the file
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Check if we need to patch device handling
    if 'def __init__(' in content and 'device=None' in content:
        print("🔧 Patching vis.py for better device handling...")
        
        # Add device fallback in SMPLX_Skeleton.__init__
        old_init = '''def __init__(
        self, device=None, batch=64,
    ):
        # offsets = smpl_offsets
        self.device = device'''
        
        new_init = '''def __init__(
        self, device=None, batch=64,
    ):
        # offsets = smpl_offsets
        # Handle device selection for Mac compatibility
        if device is None:
            if torch.backends.mps.is_available():
                device = "mps"
            elif torch.cuda.is_available():
                device = "cuda" 
            else:
                device = "cpu"
        elif device == "cuda" and not torch.cuda.is_available():
            # Fallback for Mac systems
            if torch.backends.mps.is_available():
                device = "mps"
            else:
                device = "cpu"
        self.device = device'''
        
        if old_init in content:
            content = content.replace(old_init, new_init)
            
            # Write back
            with open(file_path, 'w') as f:
                f.write(content)
            
            print(f"✅ Patched {file_path}")
            return True
    
    print(f"✅ {file_path} already patched or doesn't need patching")
    return True

def main():
    print("🔧 Fixing device selection for Mac compatibility")
    print("=" * 45)
    
    # Patch diffusion architecture
    patch_diffusion_architecture()
    
    # Patch vis file
    patch_vis_file_device()
    
    # Test device availability
    print("\n🧪 Testing device availability:")
    print("-" * 30)
    if torch.cuda.is_available():
        print("✅ CUDA available")
    else:
        print("❌ CUDA not available")
    
    if torch.backends.mps.is_available():
        print("✅ MPS (Metal) available")
    else:
        print("❌ MPS not available")
    
    print("✅ CPU available")
    
    # Determine best device
    if torch.backends.mps.is_available():
        best_device = "mps"
        print(f"🎯 Recommended device: {best_device} (Metal Performance Shaders)")
    elif torch.cuda.is_available():
        best_device = "cuda"
        print(f"🎯 Recommended device: {best_device}")
    else:
        best_device = "cpu"
        print(f"🎯 Recommended device: {best_device}")
    
    print("\n🎉 Device compatibility fix completed!")
    print("💡 You can now test the demo with: python demo_mac.py")

if __name__ == '__main__':
    main()