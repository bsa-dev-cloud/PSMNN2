"""
🧠 PSMNN Master Brain - Phoenix Spiral Mycelium Neural Network
Autonomous Business Intelligence & Application Generator Core

This is the neural evolution kernel that adapts to any business domain,
evolves strategies based on success/failure, and spawns specialized agents.
"""

import json
import time
import random
import hashlib
import threading
from datetime import datetime
from dataclasses import dataclass, asdict
from typing import Dict, List, Any, Optional, Callable
from pathlib import Path


@dataclass
class PSMNNNode:
    """Neural node that evolves based on feedback"""

    id: str
    type: str  # 'market_scanner', 'app_builder', 'sales_agent', 'evolution_tracker'
    strength: float  # 0.0 to 1.0
    connections: List[str]
    memory: Dict[str, Any]
    last_success: float
    evolution_count: int
    specialized_data: Dict[str, Any]
    narrative_context: str

    def strengthen(self, factor: float = 0.1):
        """Strengthen node based on success"""
        self.strength = min(1.0, self.strength + factor)
        self.last_success = time.time()
        self.evolution_count += 1

    def weaken(self, factor: float = 0.05):
        """Weaken node based on failure"""
        self.strength = max(0.1, self.strength - factor)

    def mutate(self, narrative: str):
        """Evolve node capabilities based on new narrative"""
        self.narrative_context = narrative
        if narrative and "sales" in narrative.lower():
            self.specialized_data["sales_tactics"] = self.specialized_data.get(
                "sales_tactics", []
            ) + [f"tactic_{random.randint(1000,9999)}"]
        elif narrative and "tech" in narrative.lower():
            self.specialized_data["tech_stacks"] = self.specialized_data.get(
                "tech_stacks", []
            ) + [f"stack_{random.randint(1000,9999)}"]


class PSMNNMasterBrain:
    """
    The core intelligence that grows like mycelium:
    - Spawns nodes for different business functions
    - Evolves based on success/failure feedback
    - Routes decisions through the strongest pathways
    - Adapts to any business narrative or domain
    """

    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)

        self.nodes: Dict[str, PSMNNNode] = {}
        self.evolution_history: List[Dict] = []
        self.current_narrative = ""
        self.active_agents: Dict[str, Any] = {}
        self.success_metrics: Dict[str, float] = {}

        # Initialize core nodes
        self._initialize_core_nodes()
        self._load_state()

    def _initialize_core_nodes(self):
        """Create the initial neural network structure"""
        core_nodes = [
            PSMNNNode(
                id="market_scanner_001",
                type="market_scanner",
                strength=0.5,
                connections=["app_builder_001", "evolution_tracker_001"],
                memory={"scanned_trends": [], "pain_points": []},
                last_success=time.time(),
                evolution_count=0,
                specialized_data={
                    "scan_sources": ["reddit", "twitter", "ycombinator", "angellist"]
                },
                narrative_context="",
            ),
            PSMNNNode(
                id="app_builder_001",
                type="app_builder",
                strength=0.6,
                connections=["sales_agent_001", "market_scanner_001"],
                memory={
                    "built_apps": [],
                    "tech_preferences": ["react", "python", "nodejs"],
                },
                last_success=time.time(),
                evolution_count=0,
                specialized_data={
                    "frameworks": ["fastapi", "nextjs", "tailwind"],
                    "deployment": ["vercel", "render", "railway"],
                },
                narrative_context="",
            ),
            PSMNNNode(
                id="sales_agent_001",
                type="sales_agent",
                strength=0.4,
                connections=["app_builder_001", "evolution_tracker_001"],
                memory={"prospects": [], "closed_deals": [], "email_templates": []},
                last_success=time.time(),
                evolution_count=0,
                specialized_data={
                    "pitch_styles": ["consultative", "direct", "problem_focused"],
                    "channels": ["email", "linkedin", "cold_call"],
                },
                narrative_context="",
            ),
            PSMNNNode(
                id="evolution_tracker_001",
                type="evolution_tracker",
                strength=0.7,
                connections=[
                    "market_scanner_001",
                    "app_builder_001",
                    "sales_agent_001",
                ],
                memory={"success_patterns": [], "failure_patterns": []},
                last_success=time.time(),
                evolution_count=0,
                specialized_data={
                    "metrics": [
                        "conversion_rate",
                        "time_to_build",
                        "client_satisfaction",
                    ],
                    "thresholds": {"success": 0.7, "failure": 0.3},
                },
                narrative_context="",
            ),
        ]

        for node in core_nodes:
            self.nodes[node.id] = node

    def adapt_to_narrative(self, narrative: str) -> Dict[str, Any]:
        """
        Main function: adapt the entire brain to a new business narrative
        This triggers evolution across all nodes
        """
        self.current_narrative = narrative

        # Analyze narrative for business signals
        signals = self._extract_business_signals(narrative)

        # Evolve relevant nodes
        evolution_results = {}
        for node_id, node in self.nodes.items():
            if any(signal in node.type for signal in signals.get("focus_areas", [])):
                node.mutate(narrative)
                evolution_results[node_id] = {
                    "strength_before": node.strength,
                    "evolution_count": node.evolution_count,
                    "new_capabilities": list(node.specialized_data.keys()),
                }

        # Spawn new specialized nodes if needed
        new_nodes = self._spawn_specialized_nodes(signals)

        self._save_state()

        return {
            "narrative": narrative,
            "signals_detected": signals,
            "nodes_evolved": evolution_results,
            "new_nodes_spawned": new_nodes,
            "brain_state": self.get_brain_status(),
        }

    def _extract_business_signals(self, narrative: str) -> Dict[str, Any]:
        """Extract business intelligence from narrative text"""
        signals = {
            "focus_areas": [],
            "target_market": "",
            "pain_points": [],
            "tech_requirements": [],
            "revenue_model": "",
            "competition_level": "medium",
        }

        narrative_lower = narrative.lower()

        # Detect focus areas
        if "crm" in narrative_lower or "customer" in narrative_lower:
            signals["focus_areas"].append("sales")
            signals["tech_requirements"].append("database")

        if "ai" in narrative_lower or "automation" in narrative_lower:
            signals["focus_areas"].append("tech")
            signals["tech_requirements"].extend(["ml", "api"])

        if "insurance" in narrative_lower or "broker" in narrative_lower:
            signals["target_market"] = "insurance_brokers"
            signals["pain_points"].append("outdated_systems")

        if "$" in narrative or "revenue" in narrative_lower:
            signals["focus_areas"].append("sales")
            signals["revenue_model"] = "subscription"

        return signals

    def _spawn_specialized_nodes(self, signals: Dict[str, Any]) -> List[str]:
        """Create new nodes based on detected business signals"""
        new_nodes = []

        for focus_area in signals.get("focus_areas", []):
            if focus_area == "sales" and not any(
                "advanced_sales" in node.type for node in self.nodes.values()
            ):
                node_id = f"advanced_sales_{int(time.time())}"
                new_node = PSMNNNode(
                    id=node_id,
                    type="advanced_sales_agent",
                    strength=0.3,
                    connections=["sales_agent_001"],
                    memory={"specialized_tactics": [], "target_segments": []},
                    last_success=time.time(),
                    evolution_count=0,
                    specialized_data={
                        "target_market": signals.get("target_market", "general"),
                        "pain_points": signals.get("pain_points", []),
                        "custom_pitches": [],
                    },
                    narrative_context=self.current_narrative,
                )
                self.nodes[node_id] = new_node
                new_nodes.append(node_id)

        return new_nodes

    def execute_business_pipeline(self, goal: str) -> Dict[str, Any]:
        """
        Execute a complete business operation using the neural network
        """
        pipeline_results = {
            "goal": goal,
            "start_time": time.time(),
            "steps_completed": [],
            "outputs": {},
            "success_score": 0.0,
        }

        # 1. Market scanning
        scanner_node = self._get_strongest_node("market_scanner")
        if scanner_node:
            scan_result = self._execute_market_scan(scanner_node, goal)
            pipeline_results["steps_completed"].append("market_scan")
            pipeline_results["outputs"]["market_data"] = scan_result

        # 2. App building
        builder_node = self._get_strongest_node("app_builder")
        if builder_node and "market_data" in pipeline_results["outputs"]:
            app_result = self._execute_app_build(
                builder_node, pipeline_results["outputs"]["market_data"]
            )
            pipeline_results["steps_completed"].append("app_build")
            pipeline_results["outputs"]["app_spec"] = app_result

        # 3. Sales execution
        sales_node = self._get_strongest_node("sales")
        if sales_node and "app_spec" in pipeline_results["outputs"]:
            sales_result = self._execute_sales_campaign(
                sales_node, pipeline_results["outputs"]["app_spec"]
            )
            pipeline_results["steps_completed"].append("sales_campaign")
            pipeline_results["outputs"]["sales_data"] = sales_result

        # Calculate success and trigger evolution
        pipeline_results["success_score"] = (
            len(pipeline_results["steps_completed"]) / 3.0
        )
        self._update_network_from_results(pipeline_results)

        pipeline_results["end_time"] = time.time()
        pipeline_results["duration"] = (
            pipeline_results["end_time"] - pipeline_results["start_time"]
        )

        return pipeline_results

    def _get_strongest_node(self, node_type: str) -> Optional[PSMNNNode]:
        """Find the strongest node of a given type"""
        candidates = [node for node in self.nodes.values() if node_type in node.type]
        if not candidates:
            return None
        return max(candidates, key=lambda n: n.strength)

    def _execute_market_scan(self, node: PSMNNNode, goal: str) -> Dict[str, Any]:
        """Execute market scanning through the node"""
        # Simulate market analysis based on node's specialized data
        scan_result = {
            "trends_identified": [f"trend_{random.randint(100,999)}" for _ in range(3)],
            "pain_points": [f"pain_{random.randint(100,999)}" for _ in range(2)],
            "market_size": random.randint(1000000, 10000000),
            "competition_density": random.choice(["low", "medium", "high"]),
            "sources_scanned": node.specialized_data.get("scan_sources", []),
            "confidence": node.strength,
        }

        # Update node memory
        node.memory["scanned_trends"].extend(scan_result["trends_identified"])
        node.memory["pain_points"].extend(scan_result["pain_points"])

        return scan_result

    def _execute_app_build(
        self, node: PSMNNNode, market_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute app building through the node"""
        app_spec = {
            "app_name": f"Solution_{random.randint(1000,9999)}",
            "target_pain_points": market_data.get("pain_points", []),
            "tech_stack": node.specialized_data.get("frameworks", ["react", "python"]),
            "features": [f"feature_{i}" for i in range(random.randint(3, 7))],
            "deployment_platform": random.choice(
                node.specialized_data.get("deployment", ["vercel"])
            ),
            "estimated_build_time": random.randint(5, 30),
            "confidence": node.strength,
        }

        # Update node memory
        node.memory["built_apps"].append(app_spec["app_name"])

        return app_spec

    def _execute_sales_campaign(
        self, node: PSMNNNode, app_spec: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute sales campaign through the node"""
        campaign_result = {
            "target_segments": [f"segment_{random.randint(100,999)}" for _ in range(2)],
            "pitch_style": random.choice(
                node.specialized_data.get("pitch_styles", ["consultative"])
            ),
            "channels_used": node.specialized_data.get("channels", ["email"]),
            "leads_generated": random.randint(10, 100),
            "meetings_booked": random.randint(2, 20),
            "estimated_revenue": random.randint(5000, 50000),
            "confidence": node.strength,
        }

        # Update node memory
        node.memory["prospects"].extend(campaign_result["target_segments"])

        return campaign_result

    def _update_network_from_results(self, results: Dict[str, Any]):
        """Update neural network strengths based on pipeline results"""
        success_score = results["success_score"]

        for node in self.nodes.values():
            if success_score > 0.7:
                node.strengthen(0.1)
            elif success_score < 0.3:
                node.weaken(0.05)

        # Log evolution
        self.evolution_history.append(
            {
                "timestamp": time.time(),
                "trigger": "pipeline_execution",
                "success_score": success_score,
                "nodes_affected": len(self.nodes),
                "narrative_context": self.current_narrative,
            }
        )

    def get_brain_status(self) -> Dict[str, Any]:
        """Get current brain status and metrics"""
        return {
            "total_nodes": len(self.nodes),
            "avg_strength": sum(node.strength for node in self.nodes.values())
            / len(self.nodes),
            "most_evolved_node": max(
                self.nodes.values(), key=lambda n: n.evolution_count
            ).id,
            "current_narrative": self.current_narrative,
            "evolution_cycles": len(self.evolution_history),
            "active_agents": len(self.active_agents),
            "nodes_by_type": {
                node_type: len([n for n in self.nodes.values() if node_type in n.type])
                for node_type in [
                    "market_scanner",
                    "app_builder",
                    "sales_agent",
                    "evolution_tracker",
                ]
            },
        }

    def _save_state(self):
        """Save brain state to disk"""
        state = {
            "nodes": {nid: asdict(node) for nid, node in self.nodes.items()},
            "evolution_history": self.evolution_history,
            "current_narrative": self.current_narrative,
            "success_metrics": self.success_metrics,
            "timestamp": time.time(),
        }

        state_file = self.data_dir / "brain_state.json"
        with open(state_file, "w") as f:
            json.dump(state, f, indent=2)

    def _load_state(self):
        """Load brain state from disk"""
        state_file = self.data_dir / "brain_state.json"
        if state_file.exists():
            try:
                with open(state_file, "r") as f:
                    state = json.load(f)

                # Restore nodes
                for nid, node_data in state.get("nodes", {}).items():
                    self.nodes[nid] = PSMNNNode(**node_data)

                self.evolution_history = state.get("evolution_history", [])
                self.current_narrative = state.get("current_narrative", "")
                self.success_metrics = state.get("success_metrics", {})

            except Exception as e:
                print(f"Error loading brain state: {e}")
                # Continue with fresh initialization


if __name__ == "__main__":
    # Test the brain
    brain = PSMNNMasterBrain()

    # Test narrative adaptation
    result = brain.adapt_to_narrative(
        "Build a CRM for insurance brokers with $2M ARR potential"
    )
    print("Narrative Adaptation Result:")
    print(json.dumps(result, indent=2))

    # Test business pipeline execution
    pipeline_result = brain.execute_business_pipeline("Create insurance broker CRM")
    print("\nPipeline Execution Result:")
    print(json.dumps(pipeline_result, indent=2, default=str))
