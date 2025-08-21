#!/usr/bin/env python3
"""
Checkpoint download helper for MotionCraft
"""

import os
import sys
import argparse

def main():
    print("📥 MotionCraft Checkpoint Download Helper")
    print("=" * 40)
    
    checkpoint_info = {
        "t2m": {
            "name": "Text-to-Motion",
            "path": "outputs/t2m_no_face_loss_l4_latentdim128_ffsize512/epoch_12.pth",
            "config": "configs/stmogen/T2M_motionx_align_Finedance_Beats2_face_no_loss_0_125b.py",
            "description": "Main text-to-motion model"
        },
        "s2g": {
            "name": "Speech-to-Gesture", 
            "path": "outputs/s2g_checkpoints/",
            "config": "configs/stmogen/S2G_Beats2_no_face_loss.py",
            "description": "Speech-to-gesture model"
        },
        "m2d": {
            "name": "Music-to-Dance",
            "path": "outputs/m2d_checkpoints/", 
            "config": "configs/stmogen/M2D_finedance_no_face_loss.py",
            "description": "Music-to-dance model"
        }
    }
    
    print("\n📋 Available Checkpoints:")
    print("-" * 25)
    for key, info in checkpoint_info.items():
        print(f"• {info['name']}: {info['description']}")
        print(f"  Expected path: {info['path']}")
        print(f"  Config: {info['config']}")
        exists = "✅" if os.path.exists(info['path']) else "❌"
        print(f"  Status: {exists}")
        print()
    
    print("🔗 Download Instructions:")
    print("1. Visit: https://drive.google.com/drive/folders/1cY7JFtmqBEsI2R_UKcIzxcsLETw1OXwF")
    print("2. Download the checkpoint files")
    print("3. Place them in the corresponding output directories:")
    print()
    
    # Create necessary directories
    for info in checkpoint_info.values():
        dir_path = os.path.dirname(info['path'])
        if dir_path and not os.path.exists(dir_path):
            os.makedirs(dir_path, exist_ok=True)
            print(f"📁 Created directory: {dir_path}")
    
    print("\n💡 Manual Download Steps:")
    print("=" * 25)
    print("1. Text-to-Motion Model:")
    print("   - Download 't2m_no_face_loss_l4_latentdim128_ffsize512/epoch_12.pth'")
    print("   - Place in: outputs/t2m_no_face_loss_l4_latentdim128_ffsize512/")
    print()
    print("2. Speech-to-Gesture Model:")
    print("   - Download S2G checkpoint files")
    print("   - Place in: outputs/s2g_checkpoints/")
    print()
    print("3. Music-to-Dance Model:")
    print("   - Download M2D checkpoint files")
    print("   - Place in: outputs/m2d_checkpoints/")
    print()
    print("🚀 After downloading, you can run:")
    print("   python tools/inference_mac.py <config> <checkpoint> --text 'your text'")

if __name__ == '__main__':
    main()