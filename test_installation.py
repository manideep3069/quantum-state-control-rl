"""
Test script to verify installation
"""

def test_imports():
    """Test all required imports"""
    print("Testing imports...")
    
    try:
        import numpy as np
        print("✅ NumPy imported successfully")
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    
    try:
        import torch
        print("✅ PyTorch imported successfully")
    except ImportError as e:
        print(f"❌ PyTorch import failed: {e}")
        return False
    
    try:
        import tensorflow as tf
        print("✅ TensorFlow imported successfully")
    except ImportError as e:
        print(f"❌ TensorFlow import failed: {e}")
        return False
    
    try:
        import qiskit
        print("✅ Qiskit imported successfully")
    except ImportError as e:
        print(f"❌ Qiskit import failed: {e}")
        return False
    
    try:
        import gym
        print("✅ Gym imported successfully")
    except ImportError as e:
        print(f"❌ Gym import failed: {e}")
        return False
    
    try:
        import streamlit as st
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        import plotly
        print("✅ Plotly imported successfully")
    except ImportError as e:
        print(f"❌ Plotly import failed: {e}")
        return False
    
    return True

def test_quantum_rl():
    """Test quantum RL modules"""
    print("\nTesting quantum RL modules...")
    
    try:
        from quantum_rl.quantum_simulator import QuantumCircuit, QuantumGates
        print("✅ Quantum simulator imported successfully")
        
        # Test basic functionality
        qc = QuantumCircuit(2)
        qc.h(0)
        state = qc.get_state()
        print(f"✅ Quantum circuit test passed: {len(state.state_vector)} qubits")
        
    except ImportError as e:
        print(f"❌ Quantum simulator import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Quantum simulator test failed: {e}")
        return False
    
    try:
        from quantum_rl.rl_environment import QuantumControlEnv
        print("✅ RL environment imported successfully")
        
        # Test basic functionality
        env = QuantumControlEnv(num_qubits=2, max_steps=10)
        obs = env.reset()
        print(f"✅ RL environment test passed: obs shape {obs.shape}")
        
    except ImportError as e:
        print(f"❌ RL environment import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ RL environment test failed: {e}")
        return False
    
    try:
        from quantum_rl.rl_agent import create_quantum_control_agent
        print("✅ RL agent imported successfully")
        
    except ImportError as e:
        print(f"❌ RL agent import failed: {e}")
        return False
    
    return True

def main():
    """Run all tests"""
    print("🧪 Testing Quantum State Control with RL Installation")
    print("=" * 50)
    
    # Test basic imports
    basic_imports_ok = test_imports()
    
    if not basic_imports_ok:
        print("\n❌ Basic imports failed. Please install required packages.")
        print("Run: pip install -r requirements.txt")
        return False
    
    # Test quantum RL modules
    quantum_rl_ok = test_quantum_rl()
    
    if not quantum_rl_ok:
        print("\n❌ Quantum RL modules failed. Please check the installation.")
        return False
    
    print("\n🎉 All tests passed! Installation is successful.")
    print("\nYou can now run:")
    print("  python demo.py          # Run the demo")
    print("  streamlit run app.py    # Run the web app")
    
    return True

if __name__ == "__main__":
    main()
