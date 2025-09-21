"""
Demo Script for Quantum State Control with Reinforcement Learning
This script demonstrates the key features of the quantum RL system
"""

import numpy as np
import matplotlib.pyplot as plt
import time
from quantum_rl.quantum_simulator import QuantumCircuit, QuantumGates, QuantumState
from quantum_rl.rl_environment import QuantumControlEnv, QuantumControlEnvDiscrete
from quantum_rl.rl_agent import create_quantum_control_agent
from quantum_rl.training_pipeline import QuantumControlExperiment


def demo_quantum_simulator():
    """Demonstrate quantum state simulation"""
    print("🔬 Quantum State Simulator Demo")
    print("=" * 40)
    
    # Create a 2-qubit quantum circuit
    qc = QuantumCircuit(2)
    
    print("Initial state: |00⟩")
    print(f"State vector: {qc.get_state().state_vector}")
    
    # Apply Hadamard gate to first qubit
    print("\nApplying H gate to qubit 0...")
    qc.h(0)
    print(f"State after H(0): {qc.get_state().state_vector}")
    
    # Apply CNOT gate
    print("\nApplying CNOT(0,1)...")
    qc.cnot(0, 1)
    print(f"State after CNOT(0,1): {qc.get_state().state_vector}")
    
    # This should create a Bell state |Φ+⟩
    bell_state = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
    target = QuantumState(bell_state, is_pure=True)
    fidelity = qc.get_state().fidelity(target)
    
    print(f"\nFidelity with Bell state |Φ+⟩: {fidelity:.4f}")
    
    # Measure the state
    print("\nMeasuring all qubits...")
    outcomes = qc.measure_all()
    print(f"Measurement outcomes: {outcomes}")
    
    print("\n✅ Quantum simulator demo completed!\n")


def demo_rl_environment():
    """Demonstrate RL environment"""
    print("🤖 RL Environment Demo")
    print("=" * 40)
    
    # Create target Bell state
    target_state = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
    
    # Create environment
    env = QuantumControlEnv(
        num_qubits=2,
        target_state=target_state,
        max_steps=10,
        noise_model={'depolarizing': 0.01}
    )
    
    print(f"Target state: {target_state}")
    print(f"Observation space: {env.observation_space.shape}")
    print(f"Action space: {env.action_space}")
    
    # Run a few random steps
    print("\nRunning random actions...")
    obs = env.reset()
    
    for step in range(5):
        # Random action
        action = env.action_space.sample()
        obs, reward, done, info = env.step(action)
        
        print(f"Step {step + 1}:")
        print(f"  Action: {action}")
        print(f"  Reward: {reward:.4f}")
        print(f"  Fidelity: {info.get('fidelity', 0):.4f}")
        print(f"  Done: {done}")
        
        if done:
            break
    
    print("\n✅ RL environment demo completed!\n")


def demo_rl_training():
    """Demonstrate RL training"""
    print("🚀 RL Training Demo")
    print("=" * 40)
    
    # Create target state
    target_state = np.array([0, 1, 0, 0], dtype=complex)  # |01⟩ state
    
    # Create environment
    env = QuantumControlEnv(
        num_qubits=2,
        target_state=target_state,
        max_steps=20,
        noise_model={}
    )
    
    print(f"Training PPO agent to reach |01⟩ state...")
    print(f"Target state: {target_state}")
    
    # Create and train agent
    trainer = create_quantum_control_agent(env, 'ppo')
    
    print("Training in progress...")
    start_time = time.time()
    
    # Train for a short time for demo
    trainer.train(total_timesteps=5000)
    
    training_time = time.time() - start_time
    print(f"Training completed in {training_time:.2f} seconds")
    
    # Evaluate agent
    print("\nEvaluating trained agent...")
    eval_results = trainer.evaluate(num_episodes=5)
    
    print(f"Evaluation results:")
    print(f"  Mean fidelity: {eval_results['mean_fidelity']:.4f}")
    print(f"  Success rate: {eval_results['success_rate']:.2%}")
    print(f"  Mean reward: {eval_results['mean_reward']:.4f}")
    
    print("\n✅ RL training demo completed!\n")


def demo_comprehensive_experiment():
    """Demonstrate comprehensive experiment"""
    print("📊 Comprehensive Experiment Demo")
    print("=" * 40)
    
    # Create experiment with multiple target states
    target_states = [
        np.array([1, 0, 0, 0], dtype=complex),  # |00⟩
        np.array([0, 1, 0, 0], dtype=complex),  # |01⟩
        np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)  # Bell state
    ]
    
    noise_models = [
        {},  # No noise
        {'depolarizing': 0.01}  # Low noise
    ]
    
    experiment = QuantumControlExperiment(
        num_qubits=2,
        target_states=target_states,
        noise_models=noise_models,
        experiment_name="demo_experiment"
    )
    
    print(f"Running experiment with {len(target_states)} target states and {len(noise_models)} noise models")
    
    # Run experiment
    results = experiment.run_comprehensive_experiment(
        agent_types=['ppo'],
        training_steps=2000,  # Short training for demo
        eval_episodes=3
    )
    
    # Display summary
    print("\nExperiment Summary:")
    for agent_type, stats in results['summary'].items():
        print(f"\n{agent_type.upper()}:")
        print(f"  Mean fidelity: {stats['mean_fidelity']:.4f} ± {stats['std_fidelity']:.4f}")
        print(f"  Success rate: {stats['mean_success_rate']:.2%} ± {stats['std_success_rate']:.2%}")
        print(f"  Experiments: {stats['num_experiments']}")
    
    print("\n✅ Comprehensive experiment demo completed!\n")


def demo_quantum_gates():
    """Demonstrate quantum gates"""
    print("⚛️ Quantum Gates Demo")
    print("=" * 40)
    
    # Single qubit gates
    print("Single Qubit Gates:")
    print(f"X gate: {QuantumGates.X}")
    print(f"Y gate: {QuantumGates.Y}")
    print(f"Z gate: {QuantumGates.Z}")
    print(f"H gate: {QuantumGates.H}")
    
    # Rotation gates
    angle = np.pi / 4
    print(f"\nRotation Gates (angle = π/4):")
    print(f"RX: {QuantumGates.rotation_x(angle)}")
    print(f"RY: {QuantumGates.rotation_y(angle)}")
    print(f"RZ: {QuantumGates.rotation_z(angle)}")
    
    # Two-qubit gates
    print(f"\nTwo-Qubit Gates:")
    print(f"CNOT: {QuantumGates.cnot()}")
    print(f"CZ: {QuantumGates.cz()}")
    
    # Demonstrate gate application
    print(f"\nGate Application Demo:")
    qc = QuantumCircuit(2)
    
    # Start with |00⟩
    print(f"Initial: {qc.get_state().state_vector}")
    
    # Apply H to first qubit
    qc.h(0)
    print(f"After H(0): {qc.get_state().state_vector}")
    
    # Apply CNOT
    qc.cnot(0, 1)
    print(f"After CNOT(0,1): {qc.get_state().state_vector}")
    
    print("\n✅ Quantum gates demo completed!\n")


def demo_noise_models():
    """Demonstrate noise models"""
    print("🌊 Noise Models Demo")
    print("=" * 40)
    
    # Create target state
    target_state = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
    
    # Test different noise levels
    noise_levels = [0, 0.01, 0.05, 0.1]
    
    print("Testing different noise levels:")
    print("Noise Level | Fidelity | Success")
    print("-" * 35)
    
    for noise_level in noise_levels:
        # Create environment with noise
        env = QuantumControlEnv(
            num_qubits=2,
            target_state=target_state,
            max_steps=10,
            noise_model={'depolarizing': noise_level}
        )
        
        # Run a few episodes
        fidelities = []
        for _ in range(5):
            obs = env.reset()
            done = False
            while not done:
                action = env.action_space.sample()
                obs, reward, done, info = env.step(action)
            
            fidelities.append(info.get('fidelity', 0))
        
        mean_fidelity = np.mean(fidelities)
        success_rate = np.mean([f > 0.9 for f in fidelities])
        
        print(f"{noise_level:11.2f} | {mean_fidelity:8.4f} | {success_rate:7.2%}")
    
    print("\n✅ Noise models demo completed!\n")


def main():
    """Run all demos"""
    print("🎉 Quantum State Control with RL - Demo Suite")
    print("=" * 50)
    print("This demo showcases the key features of the quantum RL system.\n")
    
    try:
        # Run all demos
        demo_quantum_simulator()
        demo_quantum_gates()
        demo_noise_models()
        demo_rl_environment()
        demo_rl_training()
        demo_comprehensive_experiment()
        
        print("🎊 All demos completed successfully!")
        print("\nTo run the interactive web app, use:")
        print("streamlit run app.py")
        
    except Exception as e:
        print(f"❌ Error during demo: {e}")
        print("Please check your installation and try again.")


if __name__ == "__main__":
    main()
