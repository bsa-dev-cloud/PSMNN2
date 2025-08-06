#!/usr/bin/env python3
"""
PSMNN1 Phoenix Spiral Core
Neural network engine with spiral topology
"""

import numpy as np
import time
import json
import logging
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict
import asyncio

@dataclass
class PhoenixNeuron:
    id: int
    position: tuple
    activation: float
    connections: List[int]
    regeneration_level: float = 1.0

class SpiralNeuralNetwork:
    def __init__(self, initial_size: int = 100):
        self.neurons = {}
        self.evolution_cycles = 0
        self.network_health = 1.0
        self.logger = self._setup_logger()
        
        self._initialize_spiral_network(initial_size)
        self.logger.info(f"Phoenix Spiral Network initialized with {initial_size} neurons")
        
    def _setup_logger(self):
        logger = logging.getLogger("PhoenixSpiralCore")
        logger.setLevel(logging.INFO)
        
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        log_file = log_dir / f"neural_core_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
        return logger
    
    def _initialize_spiral_network(self, size: int):
        """Initialize neurons in spiral pattern"""
        import math
        
        for i in range(size):
            t = i * (2 * math.pi / size) * 3
            radius = 1 + 0.1 * t
            
            position = (
                radius * math.cos(t),
                radius * math.sin(t),
                0.1 * t
            )
            
            neuron = PhoenixNeuron(
                id=i,
                position=position,
                activation=np.random.uniform(0.3, 0.8),
                connections=[]
            )
            
            self.neurons[i] = neuron
        
        # Create connections
        self._create_spiral_connections()
    
    def _create_spiral_connections(self):
        """Create connections based on spiral proximity"""
        neurons_list = list(self.neurons.values())
        
        for neuron in neurons_list:
            # Connect to nearby neurons
            nearby = self._find_nearby_neurons(neuron, max_distance=2.0)
            neuron.connections = nearby[:5]  # Max 5 connections initially
    
    def _find_nearby_neurons(self, reference: PhoenixNeuron, max_distance: float):
        """Find neurons within distance"""
        nearby = []
        ref_pos = reference.position
        
        for other_id, other in self.neurons.items():
            if other_id != reference.id:
                distance = np.sqrt(sum((a-b)**2 for a, b in zip(ref_pos, other.position)))
                if distance <= max_distance:
                    nearby.append(other_id)
        
        return nearby
    
    def evolve_network(self):
        """Evolve the network structure"""
        self.evolution_cycles += 1
        
        # Phoenix regeneration process
        for neuron in self.neurons.values():
            if neuron.regeneration_level < 0.5:
                neuron.regeneration_level += 0.05
                neuron.activation *= 1.1
        
        # Add new neurons occasionally
        if len(self.neurons) < 200 and np.random.random() < 0.1:
            self._add_new_neuron()
        
        self.logger.info(f"Network evolved - Cycle {self.evolution_cycles}, Neurons: {len(self.neurons)}")
    
    def _add_new_neuron(self):
        """Add a new neuron to the network"""
        new_id = max(self.neurons.keys()) + 1
        
        # Place in spiral
        import math
        t = new_id * (2 * math.pi / len(self.neurons)) * 3
        radius = 1 + 0.1 * t
        
        position = (
            radius * math.cos(t),
            radius * math.sin(t),
            0.1 * t
        )
        
        new_neuron = PhoenixNeuron(
            id=new_id,
            position=position,
            activation=np.random.uniform(0.4, 0.9),
            connections=[]
        )
        
        self.neurons[new_id] = new_neuron
        
        # Connect to nearby neurons
        nearby = self._find_nearby_neurons(new_neuron, max_distance=1.5)
        new_neuron.connections = nearby[:3]
    
    def get_network_state(self):
        """Get current network state"""
        return {
            'neuron_count': len(self.neurons),
            'evolution_cycles': self.evolution_cycles,
            'network_health': self.network_health,
            'avg_activation': np.mean([n.activation for n in self.neurons.values()]),
            'total_connections': sum(len(n.connections) for n in self.neurons.values())
        }
    
    def save_network(self, filepath: str):
        """Save network state"""
        state = self.get_network_state()
        state['timestamp'] = datetime.now().isoformat()
        
        with open(filepath, 'w') as f:
            json.dump(state, f, indent=2)

# Global network instance
phoenix_network = None

def initialize_phoenix_network(size: int = 100):
    global phoenix_network
    if phoenix_network is None:
        phoenix_network = SpiralNeuralNetwork(size)
    return phoenix_network

async def main():
    print("🧬 Phoenix Spiral Neural Network Core Starting...")
    
    network = initialize_phoenix_network(150)
    
    # Evolution loop
    try:
        while True:
            network.evolve_network()
            state = network.get_network_state()
            
            print(f"Cycles: {state['evolution_cycles']}, "
                  f"Neurons: {state['neuron_count']}, "
                  f"Health: {state['network_health']:.3f}")
            
            await asyncio.sleep(30)
            
    except KeyboardInterrupt:
        print("Neural core shutting down...")
        network.save_network("logs/final_network_state.json")

if __name__ == "__main__":
    asyncio.run(main())
