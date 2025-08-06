#!/usr/bin/env python3
"""
🔗 PSMNN Node Network System
Manages interconnected neural nodes for autonomous business intelligence
"""

import os
import json
import time
import logging
import hashlib
import sqlite3
import networkx as nx
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from collections import defaultdict, deque
import threading
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PSMNNNetwork")


@dataclass
class NetworkConnection:
    """Connection between neural nodes"""

    source_node: str
    target_node: str
    weight: float
    connection_type: str  # data, control, feedback, evolution
    strength: float
    last_activation: str
    activation_count: int
    success_rate: float


@dataclass
class NetworkCluster:
    """Cluster of related nodes"""

    cluster_id: str
    cluster_type: str  # business, creative, financial, technical
    member_nodes: List[str]
    cluster_strength: float
    specialization: str
    performance_score: float


class NodeNetworkManager:
    """Manages the neural network topology and information flow"""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)

        # Network components
        self.network_graph = nx.DiGraph()
        self.connections = {}  # connection_id -> NetworkConnection
        self.clusters = {}  # cluster_id -> NetworkCluster
        self.node_states = {}  # node_id -> current state
        self.activation_queue = deque()

        # Network parameters
        self.max_connections_per_node = 20
        self.connection_decay_rate = 0.01
        self.cluster_formation_threshold = 0.7
        self.information_flow_rate = 0.1

        # Database setup
        self.db_path = self.data_dir / "network.db"
        self.init_database()

        # Load existing network
        self.load_network()

        # Monitoring
        self.is_running = False
        self.network_thread = None

        logger.info("🔗 PSMNN Node Network Manager initialized")

    def init_database(self):
        """Initialize network database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Network connections table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS network_connections (
                    connection_id TEXT PRIMARY KEY,
                    source_node TEXT,
                    target_node TEXT,
                    weight REAL,
                    connection_type TEXT,
                    strength REAL,
                    last_activation TEXT,
                    activation_count INTEGER,
                    success_rate REAL
                )
            """
            )

            # Network clusters table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS network_clusters (
                    cluster_id TEXT PRIMARY KEY,
                    cluster_type TEXT,
                    member_nodes TEXT,
                    cluster_strength REAL,
                    specialization TEXT,
                    performance_score REAL
                )
            """
            )

            # Node states table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS node_states (
                    node_id TEXT PRIMARY KEY,
                    current_state TEXT,
                    activation_level REAL,
                    last_update TEXT,
                    input_buffer TEXT,
                    output_buffer TEXT,
                    processing_status TEXT
                )
            """
            )

            # Network flow table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS network_flow (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    source_node TEXT,
                    target_node TEXT,
                    information_type TEXT,
                    flow_volume REAL,
                    processing_time REAL,
                    success BOOLEAN
                )
            """
            )

            conn.commit()

    def add_node(self, node_id: str, node_type: str, properties: Dict[str, Any] = None):
        """Add node to network"""
        properties = properties or {}

        # Add to graph
        self.network_graph.add_node(node_id, node_type=node_type, **properties)

        # Initialize node state
        self.node_states[node_id] = {
            "current_state": "idle",
            "activation_level": 0.0,
            "last_update": datetime.now().isoformat(),
            "input_buffer": [],
            "output_buffer": [],
            "processing_status": "ready",
        }

        # Save to database
        self.save_node_state(node_id)

        logger.info(f"➕ Added node to network: {node_id} ({node_type})")

    def create_connection(
        self,
        source_node: str,
        target_node: str,
        connection_type: str = "data",
        initial_weight: float = 0.5,
    ) -> str:
        """Create connection between nodes"""
        if (
            source_node not in self.network_graph
            or target_node not in self.network_graph
        ):
            logger.error(
                f"Cannot connect non-existent nodes: {source_node} -> {target_node}"
            )
            return None

        # Check connection limits
        if self.network_graph.out_degree(source_node) >= self.max_connections_per_node:
            logger.warning(f"Node {source_node} has reached maximum connections")
            return None

        connection_id = f"{source_node}_to_{target_node}_{int(time.time())}"

        connection = NetworkConnection(
            source_node=source_node,
            target_node=target_node,
            weight=initial_weight,
            connection_type=connection_type,
            strength=initial_weight,
            last_activation=datetime.now().isoformat(),
            activation_count=0,
            success_rate=0.5,
        )

        self.connections[connection_id] = connection
        self.network_graph.add_edge(
            source_node,
            target_node,
            connection_id=connection_id,
            weight=initial_weight,
            connection_type=connection_type,
        )

        # Save to database
        self.save_connection(connection)

        logger.info(
            f"🔗 Created connection: {source_node} -> {target_node} ({connection_type})"
        )
        return connection_id

    def propagate_activation(
        self,
        source_node: str,
        activation_data: Dict[str, Any],
        propagation_strength: float = 1.0,
    ):
        """Propagate activation through network"""
        if source_node not in self.network_graph:
            return

        # Add to activation queue
        self.activation_queue.append(
            {
                "source": source_node,
                "data": activation_data,
                "strength": propagation_strength,
                "timestamp": datetime.now().isoformat(),
            }
        )

        # Update source node state
        if source_node in self.node_states:
            self.node_states[source_node]["activation_level"] = min(
                1.0,
                self.node_states[source_node]["activation_level"]
                + propagation_strength,
            )
            self.node_states[source_node]["output_buffer"].append(activation_data)

        logger.debug(
            f"📡 Propagating activation from {source_node} with strength {propagation_strength}"
        )

    def process_network_flow(self):
        """Process information flow through network"""
        processed_count = 0

        while (
            self.activation_queue and processed_count < 50
        ):  # Process up to 50 per cycle
            activation = self.activation_queue.popleft()
            processed_count += 1

            source_node = activation["source"]
            activation_data = activation["data"]
            base_strength = activation["strength"]

            # Get outgoing connections
            for target_node in self.network_graph.successors(source_node):
                edge_data = self.network_graph[source_node][target_node]
                connection_id = edge_data.get("connection_id")

                if connection_id in self.connections:
                    connection = self.connections[connection_id]

                    # Calculate transmission strength
                    transmission_strength = (
                        base_strength * connection.weight * connection.strength
                    )

                    if transmission_strength > 0.1:  # Only transmit if significant
                        # Deliver to target node
                        self.deliver_activation(
                            target_node,
                            activation_data,
                            transmission_strength,
                            connection,
                        )

                        # Update connection statistics
                        connection.activation_count += 1
                        connection.last_activation = datetime.now().isoformat()

                        # Log network flow
                        self.log_network_flow(
                            source_node,
                            target_node,
                            activation_data.get("type", "unknown"),
                            transmission_strength,
                        )

    def deliver_activation(
        self,
        target_node: str,
        activation_data: Dict[str, Any],
        strength: float,
        connection: NetworkConnection,
    ):
        """Deliver activation to target node"""
        if target_node not in self.node_states:
            return

        node_state = self.node_states[target_node]

        # Add to input buffer
        input_item = {
            "data": activation_data,
            "strength": strength,
            "source": connection.source_node,
            "connection_type": connection.connection_type,
            "timestamp": datetime.now().isoformat(),
        }

        node_state["input_buffer"].append(input_item)

        # Update activation level
        node_state["activation_level"] = min(
            1.0, node_state["activation_level"] + strength * self.information_flow_rate
        )

        # Keep buffer size manageable
        if len(node_state["input_buffer"]) > 100:
            node_state["input_buffer"] = node_state["input_buffer"][-100:]

    def get_node_inputs(self, node_id: str) -> List[Dict[str, Any]]:
        """Get pending inputs for a node"""
        if node_id not in self.node_states:
            return []

        inputs = self.node_states[node_id]["input_buffer"].copy()
        self.node_states[node_id]["input_buffer"] = []  # Clear buffer

        return inputs

    def send_node_output(
        self,
        node_id: str,
        output_data: Dict[str, Any],
        propagation_strength: float = 0.8,
    ):
        """Send output from a node"""
        if node_id not in self.node_states:
            return

        # Store in output buffer
        self.node_states[node_id]["output_buffer"].append(output_data)

        # Propagate to connected nodes
        self.propagate_activation(node_id, output_data, propagation_strength)

        # Update node state
        self.node_states[node_id]["last_update"] = datetime.now().isoformat()

    def strengthen_connection(self, connection_id: str, success_feedback: float):
        """Strengthen connection based on success feedback"""
        if connection_id not in self.connections:
            return

        connection = self.connections[connection_id]

        # Update success rate (exponential moving average)
        alpha = 0.1
        connection.success_rate = (
            1 - alpha
        ) * connection.success_rate + alpha * success_feedback

        # Adjust strength based on success rate
        if connection.success_rate > 0.7:
            connection.strength = min(1.0, connection.strength + 0.05)
            connection.weight = min(1.0, connection.weight + 0.02)
        elif connection.success_rate < 0.3:
            connection.strength = max(0.1, connection.strength - 0.05)

        # Save changes
        self.save_connection(connection)

    def weaken_connections(self):
        """Apply connection decay over time"""
        current_time = datetime.now()

        for connection in self.connections.values():
            last_activation = datetime.fromisoformat(connection.last_activation)
            hours_since_activation = (
                current_time - last_activation
            ).total_seconds() / 3600

            if hours_since_activation > 24:  # Start decay after 24 hours
                decay_factor = 1.0 - (
                    self.connection_decay_rate * (hours_since_activation - 24)
                )
                connection.strength = max(0.1, connection.strength * decay_factor)

    def form_clusters(self):
        """Identify and form clusters of related nodes"""
        # Clear existing clusters
        self.clusters.clear()

        # Use community detection algorithm
        try:
            # Convert to undirected for community detection
            undirected = self.network_graph.to_undirected()

            # Simple clustering based on node types and connection strength
            node_types = {}
            for node_id in self.network_graph.nodes():
                node_data = self.network_graph.nodes[node_id]
                node_type = node_data.get("node_type", "unknown")

                if node_type not in node_types:
                    node_types[node_type] = []
                node_types[node_type].append(node_id)

            # Create clusters for each node type
            for cluster_type, nodes in node_types.items():
                if len(nodes) >= 2:  # Only create clusters with multiple nodes
                    cluster_id = f"{cluster_type}_cluster_{int(time.time())}"

                    # Calculate cluster strength
                    internal_connections = 0
                    total_possible = len(nodes) * (len(nodes) - 1)

                    for source in nodes:
                        for target in nodes:
                            if source != target and self.network_graph.has_edge(
                                source, target
                            ):
                                internal_connections += 1

                    cluster_strength = internal_connections / max(total_possible, 1)

                    cluster = NetworkCluster(
                        cluster_id=cluster_id,
                        cluster_type=cluster_type,
                        member_nodes=nodes,
                        cluster_strength=cluster_strength,
                        specialization=f"{cluster_type}_operations",
                        performance_score=0.5,
                    )

                    self.clusters[cluster_id] = cluster
                    self.save_cluster(cluster)

                    logger.info(
                        f"🔸 Formed cluster: {cluster_id} with {len(nodes)} nodes"
                    )

        except Exception as e:
            logger.error(f"Cluster formation failed: {e}")

    def optimize_network_topology(self):
        """Optimize network structure for better performance"""
        # Remove weak connections
        connections_to_remove = []

        for connection_id, connection in self.connections.items():
            if (
                connection.strength < 0.2
                and connection.activation_count > 10
                and connection.success_rate < 0.3
            ):
                connections_to_remove.append(connection_id)

        for connection_id in connections_to_remove:
            self.remove_connection(connection_id)

        # Add beneficial connections
        self.suggest_beneficial_connections()

        # Update clusters
        self.form_clusters()

        logger.info(
            f"🔧 Network optimization: removed {len(connections_to_remove)} weak connections"
        )

    def suggest_beneficial_connections(self):
        """Suggest and create beneficial connections"""
        # Find nodes that should be connected based on type similarity and performance
        for node1 in self.network_graph.nodes():
            node1_data = self.network_graph.nodes[node1]
            node1_type = node1_data.get("node_type", "unknown")

            if self.network_graph.out_degree(node1) >= self.max_connections_per_node:
                continue

            for node2 in self.network_graph.nodes():
                if node1 == node2 or self.network_graph.has_edge(node1, node2):
                    continue

                node2_data = self.network_graph.nodes[node2]
                node2_type = node2_data.get("node_type", "unknown")

                # Create connections between complementary types
                beneficial_pairs = [
                    ("business", "financial"),
                    ("creative", "marketing"),
                    ("technical", "business"),
                    ("marketing", "financial"),
                ]

                if (node1_type, node2_type) in beneficial_pairs or (
                    node2_type,
                    node1_type,
                ) in beneficial_pairs:
                    # Check if this would be beneficial
                    if np.random.random() < 0.1:  # 10% chance to create connection
                        self.create_connection(node1, node2, "synergy", 0.3)

    def get_network_statistics(self) -> Dict[str, Any]:
        """Get comprehensive network statistics"""
        stats = {
            "total_nodes": self.network_graph.number_of_nodes(),
            "total_connections": self.network_graph.number_of_edges(),
            "network_density": nx.density(self.network_graph),
            "average_clustering": 0.0,
            "total_clusters": len(self.clusters),
            "activation_queue_size": len(self.activation_queue),
        }

        # Calculate clustering coefficient for undirected version
        try:
            undirected = self.network_graph.to_undirected()
            if undirected.number_of_nodes() > 0:
                stats["average_clustering"] = nx.average_clustering(undirected)
        except Exception as e:
            pass

        # Connection type distribution
        connection_types = defaultdict(int)
        for connection in self.connections.values():
            connection_types[connection.connection_type] += 1
        stats["connection_types"] = dict(connection_types)

        # Node type distribution
        node_types = defaultdict(int)
        for node_id in self.network_graph.nodes():
            node_type = self.network_graph.nodes[node_id].get("node_type", "unknown")
            node_types[node_type] += 1
        stats["node_types"] = dict(node_types)

        # Average connection strength
        if self.connections:
            avg_strength = np.mean(
                [conn.strength for conn in self.connections.values()]
            )
            avg_success_rate = np.mean(
                [conn.success_rate for conn in self.connections.values()]
            )
            stats["average_connection_strength"] = avg_strength
            stats["average_success_rate"] = avg_success_rate

        return stats

    def get_shortest_path(self, source: str, target: str) -> List[str]:
        """Find shortest path between nodes"""
        try:
            return nx.shortest_path(self.network_graph, source, target)
        except nx.NetworkXNoPath:
            return []

    def get_influential_nodes(self, top_n: int = 10) -> List[Tuple[str, float]]:
        """Get most influential nodes based on centrality"""
        try:
            # Use PageRank to find influential nodes
            pagerank = nx.pagerank(self.network_graph)
            sorted_nodes = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)
            return sorted_nodes[:top_n]
        except Exception as e:
            return []

    def remove_connection(self, connection_id: str):
        """Remove connection from network"""
        if connection_id not in self.connections:
            return

        connection = self.connections[connection_id]

        # Remove from graph
        if self.network_graph.has_edge(connection.source_node, connection.target_node):
            self.network_graph.remove_edge(
                connection.source_node, connection.target_node
            )

        # Remove from connections
        del self.connections[connection_id]

        # Remove from database
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM network_connections WHERE connection_id = ?",
                (connection_id,),
            )
            conn.commit()

    def save_connection(self, connection: NetworkConnection):
        """Save connection to database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT OR REPLACE INTO network_connections 
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    f"{connection.source_node}_to_{connection.target_node}",
                    connection.source_node,
                    connection.target_node,
                    connection.weight,
                    connection.connection_type,
                    connection.strength,
                    connection.last_activation,
                    connection.activation_count,
                    connection.success_rate,
                ),
            )
            conn.commit()

    def save_cluster(self, cluster: NetworkCluster):
        """Save cluster to database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT OR REPLACE INTO network_clusters 
                VALUES (?, ?, ?, ?, ?, ?)
            """,
                (
                    cluster.cluster_id,
                    cluster.cluster_type,
                    json.dumps(cluster.member_nodes),
                    cluster.cluster_strength,
                    cluster.specialization,
                    cluster.performance_score,
                ),
            )
            conn.commit()

    def save_node_state(self, node_id: str):
        """Save node state to database"""
        if node_id not in self.node_states:
            return

        state = self.node_states[node_id]
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT OR REPLACE INTO node_states 
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    node_id,
                    state["current_state"],
                    state["activation_level"],
                    state["last_update"],
                    json.dumps(state["input_buffer"]),
                    json.dumps(state["output_buffer"]),
                    state["processing_status"],
                ),
            )
            conn.commit()

    def log_network_flow(
        self,
        source_node: str,
        target_node: str,
        information_type: str,
        flow_volume: float,
    ):
        """Log information flow for analysis"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO network_flow 
                (timestamp, source_node, target_node, information_type, flow_volume, success)
                VALUES (?, ?, ?, ?, ?, ?)
            """,
                (
                    datetime.now().isoformat(),
                    source_node,
                    target_node,
                    information_type,
                    flow_volume,
                    True,
                ),
            )
            conn.commit()

    def load_network(self):
        """Load network from database"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                # Load connections
                cursor.execute("SELECT * FROM network_connections")
                for row in cursor.fetchall():
                    connection = NetworkConnection(
                        source_node=row[1],
                        target_node=row[2],
                        weight=row[3],
                        connection_type=row[4],
                        strength=row[5],
                        last_activation=row[6],
                        activation_count=row[7],
                        success_rate=row[8],
                    )

                    connection_id = row[0]
                    self.connections[connection_id] = connection

                    # Add to graph
                    self.network_graph.add_edge(
                        connection.source_node,
                        connection.target_node,
                        connection_id=connection_id,
                        weight=connection.weight,
                        connection_type=connection.connection_type,
                    )

                # Load node states
                cursor.execute("SELECT * FROM node_states")
                for row in cursor.fetchall():
                    self.node_states[row[0]] = {
                        "current_state": row[1],
                        "activation_level": row[2],
                        "last_update": row[3],
                        "input_buffer": json.loads(row[4]) if row[4] else [],
                        "output_buffer": json.loads(row[5]) if row[5] else [],
                        "processing_status": row[6],
                    }

                # Load clusters
                cursor.execute("SELECT * FROM network_clusters")
                for row in cursor.fetchall():
                    cluster = NetworkCluster(
                        cluster_id=row[0],
                        cluster_type=row[1],
                        member_nodes=json.loads(row[2]),
                        cluster_strength=row[3],
                        specialization=row[4],
                        performance_score=row[5],
                    )
                    self.clusters[row[0]] = cluster

                logger.info(
                    f"🔗 Loaded network: {len(self.connections)} connections, {len(self.clusters)} clusters"
                )

        except Exception as e:
            logger.warning(f"Could not load network: {e}")

    def start_network_processing(self):
        """Start continuous network processing"""
        if self.is_running:
            return False

        self.is_running = True
        self.network_thread = threading.Thread(target=self._network_loop, daemon=True)
        self.network_thread.start()

        logger.info("🚀 Started network processing")
        return True

    def stop_network_processing(self):
        """Stop network processing"""
        self.is_running = False
        if self.network_thread:
            self.network_thread.join(timeout=5)
        logger.info("⏹️ Stopped network processing")

    def _network_loop(self):
        """Main network processing loop"""
        while self.is_running:
            try:
                # Process network flow
                self.process_network_flow()

                # Apply connection decay (every 30 minutes)
                if int(time.time()) % 1800 == 0:
                    self.weaken_connections()

                # Optimize network (every hour)
                if int(time.time()) % 3600 == 0:
                    self.optimize_network_topology()

                # Save all node states
                for node_id in self.node_states:
                    self.save_node_state(node_id)

                time.sleep(1)  # Process every second

            except Exception as e:
                logger.error(f"Network processing error: {e}")
                time.sleep(10)


# Initialize global network manager
psmnn_network_manager = NodeNetworkManager()

if __name__ == "__main__":
    # Test network manager
    network = NodeNetworkManager()

    # Add test nodes
    network.add_node("business_1", "business", {"specialization": "lead_generation"})
    network.add_node("creative_1", "creative", {"specialization": "content_creation"})
    network.add_node(
        "financial_1", "financial", {"specialization": "revenue_optimization"}
    )

    # Create connections
    network.create_connection("business_1", "creative_1", "data", 0.8)
    network.create_connection("creative_1", "financial_1", "feedback", 0.6)

    # Test activation propagation
    activation_data = {
        "type": "market_opportunity",
        "data": {"market": "SaaS", "potential": "high"},
        "priority": 0.8,
    }

    network.propagate_activation("business_1", activation_data, 0.9)

    # Process network
    network.process_network_flow()

    # Get statistics
    stats = network.get_network_statistics()
    print("🔗 Network Statistics:")
    for key, value in stats.items():
        print(f"  {key}: {value}")

    print(f"\n📊 Network health: {len(network.connections)} connections active")
