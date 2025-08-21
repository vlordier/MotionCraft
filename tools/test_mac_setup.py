#!/usr/bin/env python3
"""
Test script to verify MotionCraft Mac setup
"""

import os
import sys
import warnings
warnings.filterwarnings("ignore")

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def test_imports():
    """Test all critical imports"""
    print("🧪 Testing MotionCraft Mac Setup")
    print("=" * 35)
    
    tests = []
    
    # Test PyTorch
    try:
        import torch
        device = "cpu"
        if torch.backends.mps.is_available():
            device = "mps"
        tests.append(("PyTorch", "✅", f"Available with {device}"))
    except Exception as e:
        tests.append(("PyTorch", "❌", str(e)))
    
    # Test PyTorch3D
    try:
        import pytorch3d
        tests.append(("PyTorch3D", "✅", f"v{pytorch3d.__version__}"))
    except Exception as e:
        tests.append(("PyTorch3D", "❌", str(e)))
    
    # Test mmcv
    try:
        import mmcv
        tests.append(("MMCV", "✅", f"Available"))
    except Exception as e:
        tests.append(("MMCV", "❌", str(e)))
    
    # Test CLIP
    try:
        import clip
        tests.append(("CLIP", "✅", "Available"))
    except Exception as e:
        tests.append(("CLIP", "❌", str(e)))
    
    # Mock rendering modules to avoid OpenGL issues
    class MockModule:
        def __getattr__(self, name):
            return lambda *args, **kwargs: None
    
    sys.modules['mogen.datasets.EMAGE_2024.utils.fast_render'] = MockModule()
    sys.modules['mogen.datasets.EMAGE_2024.utils.other_tools'] = MockModule()
    
    # Test MotionCraft modules
    try:
        from mogen.models import build_architecture
        tests.append(("MotionCraft Models", "✅", "Available"))
    except Exception as e:
        tests.append(("MotionCraft Models", "❌", str(e)))
    
    # Test config loading
    try:
        config_path = "configs/stmogen/T2M_motionx_align_Finedance_Beats2_face_no_loss_0_125b.py"
        if os.path.exists(config_path):
            cfg = mmcv.Config.fromfile(config_path)
            tests.append(("Config Loading", "✅", "Can load config files"))
        else:
            tests.append(("Config Loading", "⚠️", "Config file not found"))
    except Exception as e:
        tests.append(("Config Loading", "❌", str(e)))
    
    # Print results
    print("\n📊 Test Results:")
    print("-" * 20)
    for name, status, details in tests:
        print(f"{status} {name}: {details}")
    
    # Summary
    passed = sum(1 for _, status, _ in tests if status == "✅")
    total = len(tests)
    
    print(f"\n📈 Summary: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 MotionCraft Mac setup is working correctly!")
        print("💡 You can now download model checkpoints and run inference")
    else:
        print("⚠️  Some components need attention")
    
    # Test model architecture building
    if passed >= 4:  # If core components work
        print("\n🏗️  Testing model architecture building...")
        try:
            config_path = "configs/stmogen/T2M_motionx_align_Finedance_Beats2_face_no_loss_0_125b.py"
            if os.path.exists(config_path):
                cfg = mmcv.Config.fromfile(config_path)
                # Just test that we can access the model config
                if hasattr(cfg, 'model'):
                    print("✅ Model architecture config accessible")
                else:
                    print("⚠️  Model config not found in config file")
            else:
                print("⚠️  Config file not found for architecture test")
        except Exception as e:
            print(f"❌ Architecture test failed: {e}")

if __name__ == '__main__':
    test_imports()