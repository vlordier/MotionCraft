#!/usr/bin/env python3
"""
Fix tutel_moe import issue for Mac compatibility
Creates a mock MOE implementation for testing
"""

import os
import torch
import torch.nn as nn

def create_mock_tutel():
    """Create a mock tutel_moe module"""
    
    file_path = "mogen/models/attentions/st_attention.py"
    if not os.path.exists(file_path):
        print(f"❌ {file_path} not found")
        return False
    
    # Read the file
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Check if we need to add the import and mock
    if 'import tutel_moe' not in content and 'tutel_moe' in content:
        print("🔧 Adding mock tutel_moe for Mac compatibility...")
        
        # Add mock tutel_moe at the top
        mock_tutel = '''# Mock tutel_moe for Mac compatibility
class MockTutelMoe:
    """Mock implementation of tutel_moe for systems without proper tutel installation"""
    
    @staticmethod
    def moe_layer(gate_type=None, experts=None, **kwargs):
        """Mock MOE layer that returns a simple Linear layer"""
        input_dim = kwargs.get('model_dim', 512)
        return nn.Linear(input_dim, input_dim)
    
    @staticmethod  
    def Top2Gate(**kwargs):
        """Mock Top2Gate"""
        return nn.Identity()

# Try to import real tutel_moe, fallback to mock if not available
try:
    import tutel_moe
except ImportError:
    print("Warning: tutel_moe not found, using mock implementation for Mac compatibility")
    tutel_moe = MockTutelMoe()

'''
        
        # Find a good place to insert the mock (after existing imports)
        lines = content.split('\n')
        insert_pos = 0
        
        # Find the last import line
        for i, line in enumerate(lines):
            if line.strip().startswith('import ') or line.strip().startswith('from '):
                insert_pos = i + 1
        
        # Insert the mock after imports
        lines.insert(insert_pos, mock_tutel)
        content = '\n'.join(lines)
        
        # Write back
        with open(file_path, 'w') as f:
            f.write(content)
        
        print(f"✅ Added tutel_moe mock to {file_path}")
        return True
    else:
        print(f"✅ {file_path} already has tutel_moe import or doesn't need it")
        return True

def main():
    print("🔧 Fixing tutel_moe import for Mac compatibility") 
    print("=" * 45)
    
    # Create mock tutel
    create_mock_tutel()
    
    print("\n🎉 tutel_moe fix completed!")
    print("💡 You can now test the demo with: python demo_mac.py")
    print("⚠️  Note: Using simplified MOE implementation for Mac compatibility")

if __name__ == '__main__':
    main()