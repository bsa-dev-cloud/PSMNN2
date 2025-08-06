#!/usr/bin/env python3
"""
🧠 PSMNN Memory Store System
Advanced memory management with symbolic encoding and narrative patterns
"""

import os
import json
import time
import logging
import hashlib
import sqlite3
import pickle
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Union
from dataclasses import dataclass, asdict
from collections import defaultdict, deque
import threading
from pathlib import Path
import gzip
import base64

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PSMNNMemory")


@dataclass
class MemoryRecord:
    """Individual memory record with symbolic encoding"""

    memory_id: str
    memory_type: str  # episodic, semantic, procedural, emotional, symbolic
    content: Dict[str, Any]
    symbolic_encoding: str
    importance_score: float
    emotional_charge: float
    access_count: int
    creation_time: str
    last_access: str
    associated_patterns: List[str]
    narrative_context: str
    success_correlation: float


@dataclass
class MemoryPattern:
    """Pattern detected in memory records"""

    pattern_id: str
    pattern_type: str
    elements: List[str]
    frequency: int
    success_rate: float
    temporal_signature: str
    associated_outcomes: List[Dict[str, Any]]
    evolution_stage: int


@dataclass
class NarrativeMemory:
    """Narrative-based memory structure"""

    narrative_id: str
    story_elements: Dict[str, Any]
    character_mappings: Dict[str, str]
    plot_progression: List[Dict[str, Any]]
    symbolic_representation: str
    emotional_arc: List[float]
    outcome_predictions: Dict[str, float]


class MemoryStoreSystem:
    """Advanced memory management for PSMNN"""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)

        # Memory components
        self.memory_records = {}  # memory_id -> MemoryRecord
        self.memory_patterns = {}  # pattern_id -> MemoryPattern
        self.narrative_memories = {}  # narrative_id -> NarrativeMemory
        self.symbolic_index = defaultdict(list)  # symbol -> memory_ids
        self.temporal_index = defaultdict(list)  # time_bucket -> memory_ids

        # Memory parameters
        self.max_memory_records = 50000
        self.importance_threshold = 0.3
        self.pattern_detection_frequency = 3600  # 1 hour
        self.memory_consolidation_threshold = 0.7

        # Symbolic encoding
        self.symbol_mappings = self.load_symbol_mappings()
        self.narrative_templates = self.load_narrative_templates()

        # Database setup
        self.db_path = self.data_dir / "memory.db"
        self.init_database()

        # Load existing memories
        self.load_memories()

        # Monitoring
        self.is_running = False
        self.memory_thread = None

        logger.info("🧠 PSMNN Memory Store System initialized")

    def init_database(self):
        """Initialize memory database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Memory records table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS memory_records (
                    memory_id TEXT PRIMARY KEY,
                    memory_type TEXT,
                    content TEXT,
                    symbolic_encoding TEXT,
                    importance_score REAL,
                    emotional_charge REAL,
                    access_count INTEGER,
                    creation_time TEXT,
                    last_access TEXT,
                    associated_patterns TEXT,
                    narrative_context TEXT,
                    success_correlation REAL
                )
            """
            )

            # Memory patterns table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS memory_patterns (
                    pattern_id TEXT PRIMARY KEY,
                    pattern_type TEXT,
                    elements TEXT,
                    frequency INTEGER,
                    success_rate REAL,
                    temporal_signature TEXT,
                    associated_outcomes TEXT,
                    evolution_stage INTEGER
                )
            """
            )

            # Narrative memories table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS narrative_memories (
                    narrative_id TEXT PRIMARY KEY,
                    story_elements TEXT,
                    character_mappings TEXT,
                    plot_progression TEXT,
                    symbolic_representation TEXT,
                    emotional_arc TEXT,
                    outcome_predictions TEXT
                )
            """
            )

            # Memory associations table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS memory_associations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source_memory TEXT,
                    target_memory TEXT,
                    association_type TEXT,
                    strength REAL,
                    creation_time TEXT
                )
            """
            )

            conn.commit()

    def load_symbol_mappings(self) -> Dict[str, str]:
        """Load symbolic encoding mappings"""
        return {
            # Business symbols
            "revenue_increase": "📈",
            "client_success": "🎯",
            "market_opportunity": "💎",
            "system_upgrade": "⚡",
            "creative_breakthrough": "🌟",
            "financial_growth": "💰",
            "strategic_partnership": "🤝",
            "innovation": "💡",
            "scaling": "🚀",
            "optimization": "🔧",
            # Emotional symbols
            "high_confidence": "🦅",
            "uncertainty": "🌊",
            "excitement": "🔥",
            "focus": "🎯",
            "breakthrough": "💥",
            "harmony": "🎵",
            "tension": "⚡",
            "flow_state": "🌀",
            # Process symbols
            "evolution": "🧬",
            "connection": "🔗",
            "transformation": "🦋",
            "emergence": "🌱",
            "synthesis": "⚗️",
            "resonance": "〰️",
            "spiral": "🌀",
            "phoenix": "🔥🦅",
        }

    def load_narrative_templates(self) -> Dict[str, Dict]:
        """Load narrative structure templates"""
        return {
            "business_success": {
                "elements": ["challenge", "strategy", "execution", "outcome"],
                "character_roles": ["protagonist", "market", "competitors", "clients"],
                "plot_points": [
                    "problem_identification",
                    "solution_design",
                    "implementation",
                    "results",
                ],
                "success_patterns": [
                    "exponential_growth",
                    "market_disruption",
                    "client_delight",
                ],
            },
            "creative_breakthrough": {
                "elements": [
                    "inspiration",
                    "exploration",
                    "refinement",
                    "manifestation",
                ],
                "character_roles": ["creator", "muse", "audience", "critics"],
                "plot_points": ["spark", "development", "testing", "launch"],
                "success_patterns": [
                    "viral_spread",
                    "critical_acclaim",
                    "commercial_success",
                ],
            },
            "technical_innovation": {
                "elements": ["problem", "research", "development", "deployment"],
                "character_roles": ["innovator", "technology", "users", "ecosystem"],
                "plot_points": ["discovery", "prototyping", "optimization", "scaling"],
                "success_patterns": [
                    "adoption_curve",
                    "network_effects",
                    "platform_dominance",
                ],
            },
        }

    def store_memory(
        self,
        memory_type: str,
        content: Dict[str, Any],
        context: Dict[str, Any] = None,
        importance: float = 0.5,
    ) -> str:
        """Store new memory with symbolic encoding"""
        context = context or {}

        memory_id = f"{memory_type}_{int(time.time())}_{hashlib.md5(str(content).encode()).hexdigest()[:8]}"

        # Generate symbolic encoding
        symbolic_encoding = self.encode_symbolically(content, context)

        # Calculate emotional charge
        emotional_charge = self.calculate_emotional_charge(content, context)

        # Determine narrative context
        narrative_context = self.identify_narrative_context(content, context)

        memory_record = MemoryRecord(
            memory_id=memory_id,
            memory_type=memory_type,
            content=content,
            symbolic_encoding=symbolic_encoding,
            importance_score=importance,
            emotional_charge=emotional_charge,
            access_count=0,
            creation_time=datetime.now().isoformat(),
            last_access=datetime.now().isoformat(),
            associated_patterns=[],
            narrative_context=narrative_context,
            success_correlation=0.0,
        )

        self.memory_records[memory_id] = memory_record

        # Update indices
        self.update_indices(memory_record)

        # Save to database
        self.save_memory_record(memory_record)

        logger.info(
            f"💾 Stored memory: {memory_id} ({memory_type}) - {symbolic_encoding}"
        )
        return memory_id

    def encode_symbolically(
        self, content: Dict[str, Any], context: Dict[str, Any]
    ) -> str:
        """Convert content to symbolic representation"""
        symbols = []

        # Analyze content for symbolic elements
        content_str = str(content).lower()
        context_str = str(context).lower()
        combined_text = content_str + " " + context_str

        # Map content to symbols
        for concept, symbol in self.symbol_mappings.items():
            if concept.replace("_", " ") in combined_text:
                symbols.append(symbol)

        # Add sequence indicators
        if "success" in combined_text and "revenue" in combined_text:
            symbols.append("📈💰")

        if "creative" in combined_text and "breakthrough" in combined_text:
            symbols.append("🌟💡")

        if "evolution" in combined_text:
            symbols.append("🧬🌀")

        # Create symbolic string
        symbolic_encoding = "".join(symbols) if symbols else "📝"

        # Add narrative structure symbols
        if self.identify_narrative_structure(content, context):
            symbolic_encoding = f"📖{symbolic_encoding}📚"

        return symbolic_encoding

    def calculate_emotional_charge(
        self, content: Dict[str, Any], context: Dict[str, Any]
    ) -> float:
        """Calculate emotional intensity of memory"""
        # Analyze content for emotional indicators
        emotional_keywords = {
            "positive": [
                "success",
                "breakthrough",
                "amazing",
                "excellent",
                "outstanding",
                "achievement",
            ],
            "negative": [
                "failure",
                "problem",
                "issue",
                "concern",
                "difficulty",
                "challenge",
            ],
            "excitement": [
                "exciting",
                "thrilling",
                "incredible",
                "fantastic",
                "extraordinary",
            ],
            "confidence": ["confident", "certain", "strong", "powerful", "capable"],
            "uncertainty": [
                "uncertain",
                "unclear",
                "confusing",
                "complicated",
                "complex",
            ],
        }

        content_str = str(content).lower()
        context_str = str(context).lower()
        combined_text = content_str + " " + context_str

        emotional_scores = {}
        for emotion, keywords in emotional_keywords.items():
            score = sum(1 for keyword in keywords if keyword in combined_text)
            emotional_scores[emotion] = score / len(keywords)

        # Calculate overall emotional charge
        positive_charge = emotional_scores.get("positive", 0) + emotional_scores.get(
            "excitement", 0
        )
        negative_charge = emotional_scores.get("negative", 0)

        # Return normalized emotional charge (-1 to 1)
        return max(-1.0, min(1.0, positive_charge - negative_charge))

    def identify_narrative_context(
        self, content: Dict[str, Any], context: Dict[str, Any]
    ) -> str:
        """Identify which narrative template this memory fits"""
        content_str = str(content).lower()
        context_str = str(context).lower()
        combined_text = content_str + " " + context_str

        # Score against narrative templates
        template_scores = {}
        for template_name, template_data in self.narrative_templates.items():
            score = 0
            elements = template_data.get("elements", [])

            for element in elements:
                if element.replace("_", " ") in combined_text:
                    score += 1

            template_scores[template_name] = score / len(elements)

        # Return best matching template
        if template_scores:
            best_template = max(template_scores.items(), key=lambda x: x[1])
            if best_template[1] > 0.3:  # Minimum threshold
                return best_template[0]

        return "general"

    def identify_narrative_structure(
        self, content: Dict[str, Any], context: Dict[str, Any]
    ) -> bool:
        """Check if memory has narrative structure"""
        structural_indicators = [
            "beginning",
            "start",
            "first",
            "initially",
            "then",
            "next",
            "after",
            "subsequently",
            "finally",
            "result",
            "outcome",
            "conclusion",
        ]

        combined_text = str(content).lower() + " " + str(context).lower()

        # Count structural indicators
        structure_score = sum(
            1 for indicator in structural_indicators if indicator in combined_text
        )

        return structure_score >= 2

    def retrieve_memories(
        self, query: Dict[str, Any], limit: int = 10
    ) -> List[MemoryRecord]:
        """Retrieve memories matching query"""
        candidates = []

        query_str = str(query).lower()
        query_symbols = self.encode_symbolically(query, {})

        for memory_id, memory in self.memory_records.items():
            relevance_score = 0.0

            # Content similarity
            memory_content_str = str(memory.content).lower()
            content_overlap = len(
                set(query_str.split()) & set(memory_content_str.split())
            )
            relevance_score += content_overlap * 0.3

            # Symbolic similarity
            symbol_overlap = len(set(query_symbols) & set(memory.symbolic_encoding))
            relevance_score += symbol_overlap * 0.4

            # Importance boost
            relevance_score += memory.importance_score * 0.2

            # Recency boost
            days_old = (
                datetime.now() - datetime.fromisoformat(memory.creation_time)
            ).days
            recency_factor = max(0, 1 - (days_old / 365))  # Decay over year
            relevance_score += recency_factor * 0.1

            if relevance_score > 0.1:  # Minimum relevance threshold
                candidates.append((relevance_score, memory))

        # Sort by relevance and return top results
        candidates.sort(key=lambda x: x[0], reverse=True)
        results = [memory for _, memory in candidates[:limit]]

        # Update access counts
        for memory in results:
            memory.access_count += 1
            memory.last_access = datetime.now().isoformat()

        return results

    def create_narrative_memory(
        self, story_elements: Dict[str, Any], character_mappings: Dict[str, str] = None
    ) -> str:
        """Create narrative-structured memory"""
        character_mappings = character_mappings or {}

        narrative_id = f"narrative_{int(time.time())}_{hashlib.md5(str(story_elements).encode()).hexdigest()[:8]}"

        # Generate plot progression
        plot_progression = self.generate_plot_progression(story_elements)

        # Create symbolic representation
        symbolic_representation = self.create_narrative_symbols(
            story_elements, plot_progression
        )

        # Generate emotional arc
        emotional_arc = self.generate_emotional_arc(story_elements, plot_progression)

        # Predict outcomes
        outcome_predictions = self.predict_narrative_outcomes(
            story_elements, plot_progression
        )

        narrative_memory = NarrativeMemory(
            narrative_id=narrative_id,
            story_elements=story_elements,
            character_mappings=character_mappings,
            plot_progression=plot_progression,
            symbolic_representation=symbolic_representation,
            emotional_arc=emotional_arc,
            outcome_predictions=outcome_predictions,
        )

        self.narrative_memories[narrative_id] = narrative_memory
        self.save_narrative_memory(narrative_memory)

        logger.info(
            f"📖 Created narrative memory: {narrative_id} - {symbolic_representation}"
        )
        return narrative_id

    def generate_plot_progression(
        self, story_elements: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Generate plot progression from story elements"""
        progression = []

        # Identify key events
        events = story_elements.get("events", [])

        for i, event in enumerate(events):
            plot_point = {
                "sequence": i + 1,
                "event": event,
                "timestamp": (
                    story_elements.get("timestamps", [None])[i]
                    if i < len(story_elements.get("timestamps", []))
                    else None
                ),
                "significance": (
                    story_elements.get("significance", [0.5])[i]
                    if i < len(story_elements.get("significance", []))
                    else 0.5
                ),
                "emotional_impact": (
                    story_elements.get("emotional_impact", [0.0])[i]
                    if i < len(story_elements.get("emotional_impact", []))
                    else 0.0
                ),
            }
            progression.append(plot_point)

        return progression

    def create_narrative_symbols(
        self, story_elements: Dict[str, Any], plot_progression: List[Dict[str, Any]]
    ) -> str:
        """Create symbolic representation of narrative"""
        narrative_symbols = ["📖"]  # Start with book symbol

        # Add symbols for each plot point
        for plot_point in plot_progression:
            event_content = str(plot_point.get("event", "")).lower()

            # Map events to symbols
            if "success" in event_content:
                narrative_symbols.append("🎯")
            elif "challenge" in event_content:
                narrative_symbols.append("⚡")
            elif "breakthrough" in event_content:
                narrative_symbols.append("💥")
            elif "growth" in event_content:
                narrative_symbols.append("🌱")
            else:
                narrative_symbols.append("📝")

        narrative_symbols.append("📚")  # End with book symbol

        return "".join(narrative_symbols)

    def generate_emotional_arc(
        self, story_elements: Dict[str, Any], plot_progression: List[Dict[str, Any]]
    ) -> List[float]:
        """Generate emotional intensity curve for narrative"""
        emotional_arc = []

        for plot_point in plot_progression:
            emotional_impact = plot_point.get("emotional_impact", 0.0)
            significance = plot_point.get("significance", 0.5)

            # Combine emotional impact with significance
            arc_point = (emotional_impact * 0.7) + (significance * 0.3)
            emotional_arc.append(max(-1.0, min(1.0, arc_point)))

        return emotional_arc

    def predict_narrative_outcomes(
        self, story_elements: Dict[str, Any], plot_progression: List[Dict[str, Any]]
    ) -> Dict[str, float]:
        """Predict likely outcomes based on narrative pattern"""
        predictions = {
            "success_probability": 0.5,
            "timeline_completion": 0.5,
            "revenue_impact": 0.5,
            "satisfaction_level": 0.5,
            "scalability_potential": 0.5,
        }

        # Analyze progression for patterns
        if plot_progression:
            avg_significance = np.mean(
                [pp.get("significance", 0.5) for pp in plot_progression]
            )
            avg_emotional_impact = np.mean(
                [pp.get("emotional_impact", 0.0) for pp in plot_progression]
            )

            # Adjust predictions based on patterns
            predictions["success_probability"] = max(
                0.1, min(0.9, 0.5 + avg_emotional_impact * 0.3)
            )
            predictions["satisfaction_level"] = max(0.1, min(0.9, avg_significance))

            # Look for positive trend
            if len(plot_progression) >= 2:
                recent_significance = np.mean(
                    [pp.get("significance", 0.5) for pp in plot_progression[-2:]]
                )
                if recent_significance > avg_significance:
                    predictions["success_probability"] += 0.1
                    predictions["scalability_potential"] += 0.15

        return predictions

    def detect_memory_patterns(self):
        """Detect patterns across memories"""
        logger.info("🔍 Detecting memory patterns...")

        # Group memories by type and context
        memory_groups = defaultdict(list)

        for memory in self.memory_records.values():
            key = f"{memory.memory_type}_{memory.narrative_context}"
            memory_groups[key].append(memory)

        # Analyze each group for patterns
        for group_key, memories in memory_groups.items():
            if len(memories) >= 3:  # Need minimum memories for pattern
                self.analyze_memory_group_patterns(group_key, memories)

    def analyze_memory_group_patterns(
        self, group_key: str, memories: List[MemoryRecord]
    ):
        """Analyze patterns within a group of memories"""
        # Extract common elements
        common_symbols = self.find_common_symbols(memories)
        temporal_patterns = self.find_temporal_patterns(memories)
        success_correlations = self.find_success_correlations(memories)

        if common_symbols or temporal_patterns:
            pattern_id = f"pattern_{group_key}_{int(time.time())}"

            pattern = MemoryPattern(
                pattern_id=pattern_id,
                pattern_type=group_key,
                elements=common_symbols + temporal_patterns,
                frequency=len(memories),
                success_rate=np.mean([m.success_correlation for m in memories]),
                temporal_signature=str(temporal_patterns),
                associated_outcomes=success_correlations,
                evolution_stage=1,
            )

            self.memory_patterns[pattern_id] = pattern
            self.save_memory_pattern(pattern)

            # Associate pattern with memories
            for memory in memories:
                if pattern_id not in memory.associated_patterns:
                    memory.associated_patterns.append(pattern_id)

            logger.info(
                f"🔍 Detected pattern: {pattern_id} in {len(memories)} memories"
            )

    def find_common_symbols(self, memories: List[MemoryRecord]) -> List[str]:
        """Find common symbolic elements across memories"""
        symbol_counts = defaultdict(int)

        for memory in memories:
            for symbol in memory.symbolic_encoding:
                symbol_counts[symbol] += 1

        # Return symbols that appear in at least 50% of memories
        threshold = len(memories) * 0.5
        common_symbols = [
            symbol for symbol, count in symbol_counts.items() if count >= threshold
        ]

        return common_symbols

    def find_temporal_patterns(self, memories: List[MemoryRecord]) -> List[str]:
        """Find temporal patterns in memory creation"""
        patterns = []

        # Sort memories by creation time
        sorted_memories = sorted(memories, key=lambda m: m.creation_time)

        # Check for clustering in time
        time_diffs = []
        for i in range(1, len(sorted_memories)):
            t1 = datetime.fromisoformat(sorted_memories[i - 1].creation_time)
            t2 = datetime.fromisoformat(sorted_memories[i].creation_time)
            time_diffs.append((t2 - t1).total_seconds())

        if time_diffs:
            avg_diff = np.mean(time_diffs)
            if avg_diff < 86400:  # Less than a day
                patterns.append("rapid_succession")
            elif avg_diff > 604800:  # More than a week
                patterns.append("periodic_pattern")

        return patterns

    def find_success_correlations(
        self, memories: List[MemoryRecord]
    ) -> List[Dict[str, Any]]:
        """Find correlations between memory elements and success"""
        correlations = []

        # Analyze content elements vs success scores
        content_elements = defaultdict(list)

        for memory in memories:
            content_str = str(memory.content).lower()
            words = content_str.split()

            for word in words:
                if len(word) > 3:  # Skip short words
                    content_elements[word].append(memory.success_correlation)

        # Find elements with high success correlation
        for element, scores in content_elements.items():
            if len(scores) >= 2:
                avg_score = np.mean(scores)
                if avg_score > 0.6:
                    correlations.append(
                        {
                            "element": element,
                            "success_score": avg_score,
                            "frequency": len(scores),
                        }
                    )

        return correlations

    def consolidate_memories(self):
        """Consolidate related memories to save space"""
        # Find memories that can be consolidated
        consolidation_candidates = []

        for pattern_id, pattern in self.memory_patterns.items():
            if (
                pattern.frequency >= 5
                and pattern.success_rate > self.memory_consolidation_threshold
            ):
                # Find memories associated with this pattern
                pattern_memories = [
                    memory
                    for memory in self.memory_records.values()
                    if pattern_id in memory.associated_patterns
                ]

                if len(pattern_memories) >= 3:
                    consolidation_candidates.append((pattern, pattern_memories))

        # Perform consolidation
        for pattern, memories in consolidation_candidates:
            self.create_consolidated_memory(pattern, memories)

    def create_consolidated_memory(
        self, pattern: MemoryPattern, memories: List[MemoryRecord]
    ):
        """Create consolidated memory from pattern"""
        # Extract key information
        consolidated_content = {
            "pattern_summary": pattern.pattern_type,
            "common_elements": pattern.elements,
            "success_rate": pattern.success_rate,
            "frequency": pattern.frequency,
            "representative_cases": [
                {
                    "memory_id": memory.memory_id,
                    "content_summary": str(memory.content)[:200],
                    "success_correlation": memory.success_correlation,
                }
                for memory in sorted(
                    memories, key=lambda m: m.importance_score, reverse=True
                )[:3]
            ],
        }

        # Create consolidated memory
        consolidated_id = self.store_memory(
            memory_type="consolidated",
            content=consolidated_content,
            context={"pattern_id": pattern.pattern_id},
            importance=min(1.0, pattern.success_rate + 0.2),
        )

        # Remove original memories if they're not highly important
        memories_to_remove = [
            memory
            for memory in memories
            if memory.importance_score < 0.7 and memory.access_count < 5
        ]

        for memory in memories_to_remove:
            self.remove_memory(memory.memory_id)

        logger.info(
            f"📦 Consolidated {len(memories_to_remove)} memories into {consolidated_id}"
        )

    def remove_memory(self, memory_id: str):
        """Remove memory from store"""
        if memory_id in self.memory_records:
            del self.memory_records[memory_id]

            # Remove from database
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "DELETE FROM memory_records WHERE memory_id = ?", (memory_id,)
                )
                conn.commit()

    def update_indices(self, memory_record: MemoryRecord):
        """Update memory indices"""
        # Symbolic index
        for symbol in memory_record.symbolic_encoding:
            self.symbolic_index[symbol].append(memory_record.memory_id)

        # Temporal index
        creation_time = datetime.fromisoformat(memory_record.creation_time)
        time_bucket = creation_time.strftime("%Y-%m-%d")
        self.temporal_index[time_bucket].append(memory_record.memory_id)

    def save_memory_record(self, memory: MemoryRecord):
        """Save memory record to database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT OR REPLACE INTO memory_records VALUES 
                (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    memory.memory_id,
                    memory.memory_type,
                    json.dumps(memory.content),
                    memory.symbolic_encoding,
                    memory.importance_score,
                    memory.emotional_charge,
                    memory.access_count,
                    memory.creation_time,
                    memory.last_access,
                    json.dumps(memory.associated_patterns),
                    memory.narrative_context,
                    memory.success_correlation,
                ),
            )
            conn.commit()

    def save_memory_pattern(self, pattern: MemoryPattern):
        """Save memory pattern to database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT OR REPLACE INTO memory_patterns VALUES 
                (?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    pattern.pattern_id,
                    pattern.pattern_type,
                    json.dumps(pattern.elements),
                    pattern.frequency,
                    pattern.success_rate,
                    pattern.temporal_signature,
                    json.dumps(pattern.associated_outcomes),
                    pattern.evolution_stage,
                ),
            )
            conn.commit()

    def save_narrative_memory(self, narrative: NarrativeMemory):
        """Save narrative memory to database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT OR REPLACE INTO narrative_memories VALUES 
                (?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    narrative.narrative_id,
                    json.dumps(narrative.story_elements),
                    json.dumps(narrative.character_mappings),
                    json.dumps(narrative.plot_progression),
                    narrative.symbolic_representation,
                    json.dumps(narrative.emotional_arc),
                    json.dumps(narrative.outcome_predictions),
                ),
            )
            conn.commit()

    def load_memories(self):
        """Load memories from database"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                # Load memory records
                cursor.execute("SELECT * FROM memory_records")
                for row in cursor.fetchall():
                    memory = MemoryRecord(
                        memory_id=row[0],
                        memory_type=row[1],
                        content=json.loads(row[2]),
                        symbolic_encoding=row[3],
                        importance_score=row[4],
                        emotional_charge=row[5],
                        access_count=row[6],
                        creation_time=row[7],
                        last_access=row[8],
                        associated_patterns=json.loads(row[9]),
                        narrative_context=row[10],
                        success_correlation=row[11],
                    )
                    self.memory_records[row[0]] = memory
                    self.update_indices(memory)

                # Load memory patterns
                cursor.execute("SELECT * FROM memory_patterns")
                for row in cursor.fetchall():
                    pattern = MemoryPattern(
                        pattern_id=row[0],
                        pattern_type=row[1],
                        elements=json.loads(row[2]),
                        frequency=row[3],
                        success_rate=row[4],
                        temporal_signature=row[5],
                        associated_outcomes=json.loads(row[6]),
                        evolution_stage=row[7],
                    )
                    self.memory_patterns[row[0]] = pattern

                # Load narrative memories
                cursor.execute("SELECT * FROM narrative_memories")
                for row in cursor.fetchall():
                    narrative = NarrativeMemory(
                        narrative_id=row[0],
                        story_elements=json.loads(row[1]),
                        character_mappings=json.loads(row[2]),
                        plot_progression=json.loads(row[3]),
                        symbolic_representation=row[4],
                        emotional_arc=json.loads(row[5]),
                        outcome_predictions=json.loads(row[6]),
                    )
                    self.narrative_memories[row[0]] = narrative

                logger.info(
                    f"🧠 Loaded {len(self.memory_records)} memories, {len(self.memory_patterns)} patterns"
                )

        except Exception as e:
            logger.warning(f"Could not load memories: {e}")

    def get_memory_statistics(self) -> Dict[str, Any]:
        """Get memory system statistics"""
        return {
            "total_memories": len(self.memory_records),
            "total_patterns": len(self.memory_patterns),
            "total_narratives": len(self.narrative_memories),
            "memory_types": dict(
                defaultdict(
                    int,
                    {
                        memory.memory_type: sum(
                            1
                            for m in self.memory_records.values()
                            if m.memory_type == memory.memory_type
                        )
                        for memory in self.memory_records.values()
                    },
                )
            ),
            "average_importance": (
                np.mean([m.importance_score for m in self.memory_records.values()])
                if self.memory_records
                else 0
            ),
            "average_emotional_charge": (
                np.mean([m.emotional_charge for m in self.memory_records.values()])
                if self.memory_records
                else 0
            ),
            "symbolic_diversity": len(self.symbolic_index),
            "temporal_span_days": len(self.temporal_index),
        }


# Initialize global memory store
psmnn_memory_store = MemoryStoreSystem()

if __name__ == "__main__":
    # Test memory store
    memory_store = MemoryStoreSystem()

    # Test memory storage
    test_content = {
        "event": "successful_client_meeting",
        "details": "Closed $50k deal with enterprise client",
        "outcome": "revenue_increase",
        "satisfaction": "high",
    }

    test_context = {
        "market": "enterprise_saas",
        "strategy": "consultative_selling",
        "timeline": "q4_2024",
    }

    memory_id = memory_store.store_memory("business", test_content, test_context, 0.9)

    # Test memory retrieval
    query = {"event": "client_meeting", "outcome": "success"}
    retrieved = memory_store.retrieve_memories(query, 5)

    print(f"🧠 Stored memory: {memory_id}")
    print(f"📚 Retrieved {len(retrieved)} relevant memories")

    # Test narrative memory
    story_elements = {
        "events": [
            "market_research",
            "product_development",
            "client_acquisition",
            "revenue_growth",
        ],
        "significance": [0.7, 0.8, 0.9, 1.0],
        "emotional_impact": [0.2, 0.5, 0.8, 0.9],
    }

    narrative_id = memory_store.create_narrative_memory(story_elements)
    print(f"📖 Created narrative: {narrative_id}")

    # Get statistics
    stats = memory_store.get_memory_statistics()
    print("🧠 Memory Statistics:")
    for key, value in stats.items():
        print(f"  {key}: {value}")
