#!/usr/bin/env python3
"""
Fix SMPLX skeleton path issue for Mac inference
This script patches the hardcoded path in vis.py
"""

import os
import numpy as np

def create_smplx_skeleton_file():
    """Create a dummy SMPLX skeleton file for testing"""
    
    # Create the directory structure
    target_dir = "mogen/models/utils"
    os.makedirs(target_dir, exist_ok=True)
    
    target_file = os.path.join(target_dir, "smplx_neu_J_1.npy")
    
    if os.path.exists(target_file):
        print(f"✅ {target_file} already exists")
        return
    
    # Create a dummy SMPLX skeleton with 55 joints (standard SMPLX)
    # This is a simplified skeleton for testing - not the actual SMPLX model
    print("🏗️  Creating dummy SMPLX skeleton for testing...")
    
    # SMPLX has 55 joints (22 body + 15 hand left + 15 hand right + 3 face)
    # Each joint has 3D coordinates
    dummy_skeleton = np.zeros((55, 3), dtype=np.float32)
    
    # Set some basic skeleton structure (very simplified)
    # Root joint at origin
    dummy_skeleton[0] = [0, 0, 0]  # pelvis
    
    # Basic body joints positions (simplified)
    joint_positions = {
        1: [0, 0.1, 0],    # left_hip
        2: [0, -0.1, 0],   # right_hip  
        3: [0, 0.15, 0],   # spine1
        4: [0, -0.4, 0],   # left_knee
        5: [0, -0.4, 0],   # right_knee
        6: [0, 0.3, 0],    # spine2
        7: [0, -0.8, 0],   # left_ankle
        8: [0, -0.8, 0],   # right_ankle
        9: [0, 0.45, 0],   # spine3
        12: [0, 0.6, 0],   # neck
        13: [-0.15, 0.55, 0], # left_collar
        14: [0.15, 0.55, 0],  # right_collar
        15: [0, 0.75, 0],  # head
        16: [-0.3, 0.55, 0],  # left_shoulder
        17: [0.3, 0.55, 0],   # right_shoulder
        18: [-0.6, 0.4, 0],   # left_elbow
        19: [0.6, 0.4, 0],    # right_elbow
        20: [-0.9, 0.25, 0],  # left_wrist
        21: [0.9, 0.25, 0],   # right_wrist
    }
    
    for joint_idx, pos in joint_positions.items():
        if joint_idx < 55:
            dummy_skeleton[joint_idx] = pos
    
    # Fill remaining joints with small variations
    for i in range(22, 55):
        dummy_skeleton[i] = [np.random.normal(0, 0.1), np.random.normal(0, 0.1), np.random.normal(0, 0.1)]
    
    # Save the dummy skeleton
    np.save(target_file, dummy_skeleton)
    print(f"✅ Created dummy SMPLX skeleton: {target_file}")
    print("⚠️  Note: This is a simplified skeleton for testing only")
    print("   For full functionality, download the official SMPLX model")

def patch_vis_file():
    """Patch the vis.py file to use relative path"""
    
    vis_file = "mogen/models/utils/vis.py"
    if not os.path.exists(vis_file):
        print(f"❌ {vis_file} not found")
        return False
    
    # Read the file
    with open(vis_file, 'r') as f:
        content = f.read()
    
    # Check if already patched
    if 'smplx_neu_J_1.npy' in content and '/workspace/user_code/STMoGen/' in content:
        print("🔧 Patching vis.py to use relative path...")
        
        # Replace the hardcoded path
        old_path = '/workspace/user_code/STMoGen/mogen/models/utils/smplx_neu_J_1.npy'
        new_path = 'mogen/models/utils/smplx_neu_J_1.npy'
        
        # Get the directory of the vis.py file
        vis_dir = os.path.dirname(vis_file)
        relative_path = os.path.join(os.path.dirname(__file__), new_path)
        relative_path = os.path.relpath(relative_path, vis_dir)
        
        content = content.replace(
            f'self.J = np.load("{old_path}")',
            f'self.J = np.load(os.path.join(os.path.dirname(__file__), "smplx_neu_J_1.npy"))'
        )
        
        # Make sure os is imported
        if 'import os' not in content:
            content = 'import os\n' + content
        
        # Write back
        with open(vis_file, 'w') as f:
            f.write(content)
        
        print(f"✅ Patched {vis_file}")
        return True
    else:
        print(f"✅ {vis_file} already patched or doesn't need patching")
        return True

def main():
    print("🔧 Fixing SMPLX skeleton path issue")
    print("=" * 35)
    
    # Create dummy skeleton file
    create_smplx_skeleton_file()
    
    # Patch the vis.py file
    patch_vis_file()
    
    print("\n🎉 SMPLX path fix completed!")
    print("💡 You can now test the demo with: python demo_mac.py")

if __name__ == '__main__':
    main()