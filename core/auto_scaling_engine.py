"""
🚀 Auto Scaling Engine - PSMNN Dynamic Resource Allocation
Automatically scales PSMNN brain resources based on demand and success patterns
"""

import time
import threading
import psutil
import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass
class ScalingMetrics:
    """Metrics for scaling decisions"""

    cpu_usage: float
    memory_usage: float
    node_count: int
    active_pipelines: int
    success_rate: float
    response_time: float
    timestamp: float


class AutoScalingEngine:
    """
    Intelligent scaling system that:
    - Monitors PSMNN performance metrics
    - Automatically spawns/removes nodes based on load
    - Optimizes resource allocation
    - Prevents cascade failures
    """

    def __init__(self, brain_instance, config: Dict[str, Any] = None):
        self.brain = brain_instance
        self.config = config or self._default_config()

        self.metrics_history: List[ScalingMetrics] = []
        self.scaling_events: List[Dict] = []
        self.is_monitoring = False
        self.monitor_thread = None

        # Resource thresholds
        self.cpu_threshold_high = self.config.get("cpu_threshold_high", 80.0)
        self.cpu_threshold_low = self.config.get("cpu_threshold_low", 20.0)
        self.memory_threshold_high = self.config.get("memory_threshold_high", 85.0)
        self.memory_threshold_low = self.config.get("memory_threshold_low", 30.0)

        # Node scaling limits
        self.max_nodes_per_type = self.config.get("max_nodes_per_type", 10)
        self.min_nodes_per_type = self.config.get("min_nodes_per_type", 1)

        # Performance thresholds
        self.success_rate_threshold = self.config.get("success_rate_threshold", 0.7)
        self.response_time_threshold = self.config.get("response_time_threshold", 5.0)

        # Scaling cooldown (prevent rapid scaling)
        self.scaling_cooldown = self.config.get("scaling_cooldown", 60)  # seconds
        self.last_scale_time = 0

    def _default_config(self) -> Dict[str, Any]:
        """Default scaling configuration"""
        return {
            "monitoring_interval": 10,
            "cpu_threshold_high": 80.0,
            "cpu_threshold_low": 20.0,
            "memory_threshold_high": 85.0,
            "memory_threshold_low": 30.0,
            "max_nodes_per_type": 10,
            "min_nodes_per_type": 1,
            "success_rate_threshold": 0.7,
            "response_time_threshold": 5.0,
            "scaling_cooldown": 60,
            "auto_optimize": True,
            "predictive_scaling": True,
        }

    def start_monitoring(self):
        """Start the monitoring and auto-scaling system"""
        if not self.is_monitoring:
            self.is_monitoring = True
            self.monitor_thread = threading.Thread(
                target=self._monitoring_loop, daemon=True
            )
            self.monitor_thread.start()
            print("🚀 Auto Scaling Engine started monitoring")

    def stop_monitoring(self):
        """Stop the monitoring system"""
        self.is_monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        print("⏹️ Auto Scaling Engine stopped")

    def _monitoring_loop(self):
        """Main monitoring loop"""
        while self.is_monitoring:
            try:
                metrics = self._collect_metrics()
                self.metrics_history.append(metrics)

                if len(self.metrics_history) > 100:
                    self.metrics_history = self.metrics_history[-100:]

                self._evaluate_scaling_needs(metrics)

                if self.config.get("auto_optimize", True):
                    self._optimize_nodes()

                if self.config.get("predictive_scaling", True):
                    self._predictive_scaling()

                time.sleep(self.config.get("monitoring_interval", 10))

            except Exception as e:
                print(f"Error in monitoring loop: {e}")
                time.sleep(5)

    def _collect_metrics(self) -> ScalingMetrics:
        """Collect current system and brain metrics"""
        cpu_usage = psutil.cpu_percent(interval=1)
        memory_usage = psutil.virtual_memory().percent

        brain_status = self.brain.get_brain_status()
        node_count = brain_status.get("total_nodes", 0)
        active_agents = brain_status.get("active_agents", 0)

        recent_successes = [
            event
            for event in self.brain.evolution_history[-10:]
            if event.get("success_score", 0) > self.success_rate_threshold
        ]
        success_rate = len(recent_successes) / max(
            1, len(self.brain.evolution_history[-10:])
        )

        response_time = self._estimate_response_time()

        return ScalingMetrics(
            cpu_usage=cpu_usage,
            memory_usage=memory_usage,
            node_count=node_count,
            active_pipelines=active_agents,
            success_rate=success_rate,
            response_time=response_time,
            timestamp=time.time(),
        )

    def _estimate_response_time(self) -> float:
        """Estimate average response time"""
        if not self.brain.evolution_history:
            return 1.0

        recent_events = self.brain.evolution_history[-5:]
        avg_time = sum(event.get("duration", 1.0) for event in recent_events) / len(
            recent_events
        )
        return avg_time

    def _evaluate_scaling_needs(self, metrics: ScalingMetrics):
        """Evaluate if scaling is needed"""
        current_time = time.time()

        if current_time - self.last_scale_time < self.scaling_cooldown:
            return

        scaling_decision = self._make_scaling_decision(metrics)

        if scaling_decision["action"] != "none":
            self._execute_scaling(scaling_decision)
            self.last_scale_time = current_time

    def _make_scaling_decision(self, metrics: ScalingMetrics) -> Dict[str, Any]:
        """Make intelligent scaling decisions"""
        decision = {
            "action": "none",
            "target_type": None,
            "reason": "",
            "metrics": asdict(metrics),
        }

        # Scale up conditions
        if (
            metrics.cpu_usage > self.cpu_threshold_high
            or metrics.memory_usage > self.memory_threshold_high
            or metrics.success_rate < self.success_rate_threshold
            or metrics.response_time > self.response_time_threshold
        ):

            brain_status = self.brain.get_brain_status()
            nodes_by_type = brain_status.get("nodes_by_type", {})

            if metrics.success_rate < self.success_rate_threshold:
                decision["target_type"] = "sales_agent"
                decision["reason"] = f"Low success rate: {metrics.success_rate:.2f}"
            elif metrics.response_time > self.response_time_threshold:
                decision["target_type"] = "app_builder"
                decision["reason"] = f"High response time: {metrics.response_time:.2f}s"
            elif metrics.cpu_usage > self.cpu_threshold_high:
                decision["target_type"] = "market_scanner"
                decision["reason"] = f"High CPU usage: {metrics.cpu_usage:.1f}%"

            current_count = nodes_by_type.get(decision["target_type"], 0)
            if current_count < self.max_nodes_per_type:
                decision["action"] = "scale_up"
            else:
                decision["action"] = "optimize"
                decision["reason"] += " (max nodes reached, optimizing instead)"

        # Scale down conditions
        elif (
            metrics.cpu_usage < self.cpu_threshold_low
            and metrics.memory_usage < self.memory_threshold_low
            and metrics.success_rate > 0.9
            and metrics.response_time < 2.0
        ):

            brain_status = self.brain.get_brain_status()
            nodes_by_type = brain_status.get("nodes_by_type", {})

            scalable_types = {
                node_type: count
                for node_type, count in nodes_by_type.items()
                if count > self.min_nodes_per_type
            }

            if scalable_types:
                decision["target_type"] = max(scalable_types, key=scalable_types.get)
                decision["action"] = "scale_down"
                decision["reason"] = f"Low resource usage, excess capacity detected"

        return decision

    def _execute_scaling(self, decision: Dict[str, Any]):
        """Execute the scaling decision"""
        action = decision["action"]
        target_type = decision["target_type"]
        reason = decision["reason"]

        try:
            if action == "scale_up":
                self._scale_up_nodes(target_type)
                print(f"⬆️ Scaled up {target_type} nodes. Reason: {reason}")

            elif action == "scale_down":
                self._scale_down_nodes(target_type)
                print(f"⬇️ Scaled down {target_type} nodes. Reason: {reason}")

            elif action == "optimize":
                self._optimize_specific_type(target_type)
                print(f"🔧 Optimized {target_type} nodes. Reason: {reason}")

            self.scaling_events.append(
                {
                    "timestamp": time.time(),
                    "action": action,
                    "target_type": target_type,
                    "reason": reason,
                    "metrics_snapshot": decision["metrics"],
                }
            )

        except Exception as e:
            print(f"Error executing scaling action {action}: {e}")

    def _scale_up_nodes(self, node_type: str):
        """Add new nodes of the specified type"""
        from core.psmnn_master_brain import PSMNNNode

        new_node_id = f"{node_type}_{int(time.time())}"

        if node_type == "market_scanner":
            new_node = PSMNNNode(
                id=new_node_id,
                type="market_scanner",
                strength=0.4,
                connections=["app_builder_001"],
                memory={"scanned_trends": [], "pain_points": []},
                last_success=time.time(),
                evolution_count=0,
                specialized_data={
                    "scan_sources": [
                        "reddit",
                        "twitter",
                        "producthunt",
                        "indie_hackers",
                    ]
                },
                narrative_context=self.brain.current_narrative,
            )

        elif node_type == "app_builder":
            new_node = PSMNNNode(
                id=new_node_id,
                type="app_builder",
                strength=0.4,
                connections=["sales_agent_001"],
                memory={
                    "built_apps": [],
                    "tech_preferences": ["react", "python", "go"],
                },
                last_success=time.time(),
                evolution_count=0,
                specialized_data={
                    "frameworks": ["fastapi", "nextjs", "svelte"],
                    "deployment": ["vercel", "railway", "fly"],
                },
                narrative_context=self.brain.current_narrative,
            )

        elif node_type == "sales_agent":
            new_node = PSMNNNode(
                id=new_node_id,
                type="sales_agent",
                strength=0.4,
                connections=["app_builder_001"],
                memory={"prospects": [], "closed_deals": [], "email_templates": []},
                last_success=time.time(),
                evolution_count=0,
                specialized_data={
                    "pitch_styles": ["value_based", "consultative", "solution_focused"],
                    "channels": ["email", "linkedin", "twitter_dm"],
                },
                narrative_context=self.brain.current_narrative,
            )

        else:
            new_node = PSMNNNode(
                id=new_node_id,
                type=node_type,
                strength=0.4,
                connections=[],
                memory={},
                last_success=time.time(),
                evolution_count=0,
                specialized_data={},
                narrative_context=self.brain.current_narrative,
            )

        self.brain.nodes[new_node_id] = new_node
        print(f"✅ Created new {node_type} node: {new_node_id}")

    def _scale_down_nodes(self, node_type: str):
        """Remove weakest nodes of the specified type"""
        matching_nodes = [
            (nid, node)
            for nid, node in self.brain.nodes.items()
            if node_type in node.type
        ]

        if len(matching_nodes) <= self.min_nodes_per_type:
            print(f"Cannot scale down {node_type}: at minimum node count")
            return

        weakest_node = min(matching_nodes, key=lambda x: x[1].strength)
        node_id, node = weakest_node

        del self.brain.nodes[node_id]
        print(
            f"❌ Removed weak {node_type} node: {node_id} (strength: {node.strength:.2f})"
        )

    def _optimize_specific_type(self, node_type: str):
        """Optimize existing nodes of specific type"""
        matching_nodes = [
            node for node in self.brain.nodes.values() if node_type in node.type
        ]

        for node in matching_nodes:
            if node.strength > 0.6:
                node.strengthen(0.05)

            if self.brain.current_narrative:
                node.mutate(self.brain.current_narrative)

        print(f"🔧 Optimized {len(matching_nodes)} {node_type} nodes")

    def _optimize_nodes(self):
        """General node optimization based on performance"""
        optimized_count = 0

        for node in self.brain.nodes.values():
            if node.strength > 0.7 and time.time() - node.last_success < 3600:
                node.strengthen(0.02)
                optimized_count += 1
            elif node.strength < 0.4 and time.time() - node.last_success > 7200:
                node.weaken(0.01)

        if optimized_count > 0:
            print(f"🔧 Auto-optimized {optimized_count} nodes")

    def _predictive_scaling(self):
        """Predict future scaling needs based on trends"""
        if len(self.metrics_history) < 10:
            return

        recent_metrics = self.metrics_history[-10:]

        cpu_trend = (recent_metrics[-1].cpu_usage - recent_metrics[0].cpu_usage) / len(
            recent_metrics
        )
        success_trend = (
            recent_metrics[-1].success_rate - recent_metrics[0].success_rate
        ) / len(recent_metrics)

        # Predict scaling needs
        if cpu_trend > 5.0 and recent_metrics[-1].cpu_usage > 60:
            print("📈 Predictive scaling: CPU usage trending up, preparing to scale")
            # Could trigger preemptive scaling here

        if success_trend < -0.05 and recent_metrics[-1].success_rate < 0.8:
            print(
                "📉 Predictive scaling: Success rate declining, preparing sales optimization"
            )

    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling engine status"""
        if not self.metrics_history:
            latest_metrics = None
        else:
            latest_metrics = asdict(self.metrics_history[-1])

        return {
            "is_monitoring": self.is_monitoring,
            "total_scaling_events": len(self.scaling_events),
            "recent_events": self.scaling_events[-5:],
            "latest_metrics": latest_metrics,
            "config": self.config,
            "brain_node_count": len(self.brain.nodes),
            "uptime": time.time()
            - (
                self.metrics_history[0].timestamp
                if self.metrics_history
                else time.time()
            ),
        }


if __name__ == "__main__":
    # Test the scaling engine
    from core.psmnn_master_brain import PSMNNMasterBrain

    brain = PSMNNMasterBrain()
    scaler = AutoScalingEngine(brain)

    print("Starting auto-scaling engine test...")
    scaler.start_monitoring()

    # Let it run for a bit
    time.sleep(30)

    # Check status
    status = scaler.get_scaling_status()
    print("Scaling Status:")
    print(json.dumps(status, indent=2, default=str))

    scaler.stop_monitoring()
