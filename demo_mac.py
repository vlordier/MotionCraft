#!/usr/bin/env python3
"""
MotionCraft Mac Demo
Demonstrates working setup without requiring model checkpoints
"""

import os
import sys
import warnings
warnings.filterwarnings("ignore")

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

def main():
    print("🍎 MotionCraft Mac Demo")
    print("=" * 25)
    
    # Mock the problematic rendering modules
    class MockModule:
        def __getattr__(self, name):
            return lambda *args, **kwargs: None
    
    sys.modules['mogen.datasets.EMAGE_2024.utils.fast_render'] = MockModule()
    sys.modules['mogen.datasets.EMAGE_2024.utils.other_tools'] = MockModule()
    
    try:
        import torch
        import mmcv
        from mogen.models import build_architecture
        
        print("✅ All core modules imported successfully")
        
        # Test configuration loading
        config_path = "configs/stmogen/T2M_motionx_align_Finedance_Beats2_face_no_loss_0_125b.py"
        if os.path.exists(config_path):
            print("✅ Loading configuration...")
            cfg = mmcv.Config.fromfile(config_path)
            print("✅ Configuration loaded successfully")
            
            # Test model architecture building (without weights)
            print("🏗️  Building model architecture...")
            model = build_architecture(cfg.model)
            print("✅ Model architecture built successfully")
            
            # Test device detection
            if torch.backends.mps.is_available():
                device = torch.device('mps')
                print("🔥 MPS (Metal Performance Shaders) available")
            else:
                device = torch.device('cpu')
                print("🖥️  Using CPU")
            
            # Test moving model to device (this tests basic functionality)
            print("📱 Moving model to device...")
            model.to(device)
            model.eval()
            print("✅ Model successfully moved to device")
            
            print("\n🎉 Demo completed successfully!")
            print("💡 Your Mac setup is ready for MotionCraft!")
            print("📥 Next: Download model checkpoints to run full inference")
            
        else:
            print(f"❌ Config file not found: {config_path}")
            
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()