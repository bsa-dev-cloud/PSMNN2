#!/usr/bin/env python3
# mrblack_backend.py
# Backend service for Mr. Black's Universe - 3D Multiverse Battle Royale

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import logging
from datetime import datetime
import json
import os
import random

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Mr. Black's Universe Backend",
    description="Backend service for Mr. Black's Universe 3D multiverse battle royale",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MrBlackBackend:
    def __init__(self):
        self.status = "INITIALIZING"
        self.mr_black_variants = {
            "classic": {"name": "Classic Mr. Black", "power": 100, "speed": 80, "dimension": "Origin"},
            "shadow": {"name": "Shadow Mr. Black", "power": 85, "speed": 120, "dimension": "Shadow Realm"},
            "cyber": {"name": "Cyber Mr. Black", "power": 110, "speed": 90, "dimension": "Digital Space"},
            "fire": {"name": "Fire Mr. Black", "power": 130, "speed": 70, "dimension": "Inferno"},
            "ice": {"name": "Ice Mr. Black", "power": 95, "speed": 85, "dimension": "Frozen Wasteland"},
            "void": {"name": "Void Mr. Black", "power": 150, "speed": 60, "dimension": "The Void"},
            "time": {"name": "Time Mr. Black", "power": 105, "speed": 100, "dimension": "Temporal Zone"},
            "quantum": {"name": "Quantum Mr. Black", "power": 120, "speed": 110, "dimension": "Quantum Realm"}
        }
        self.sprunkie_companions = {
            "sonic": {"name": "Sonic Sprunkie", "ability": "Speed Boost", "rarity": "Common"},
            "shield": {"name": "Shield Sprunkie", "ability": "Protection", "rarity": "Uncommon"},
            "heal": {"name": "Heal Sprunkie", "ability": "Health Regeneration", "rarity": "Rare"},
            "power": {"name": "Power Sprunkie", "ability": "Damage Amplifier", "rarity": "Epic"},
            "portal": {"name": "Portal Sprunkie", "ability": "Dimensional Travel", "rarity": "Legendary"}
        }
        self.active_matches = {}
        self.active_players = {}
        self.dimensions = list(set(variant["dimension"] for variant in self.mr_black_variants.values()))
        
    async def initialize(self):
        """Initialize the Mr. Black's Universe backend"""
        logger.info("🌌 Initializing Mr. Black's Universe Backend...")
        self.status = "RUNNING"
        logger.info("✅ Mr. Black's Universe Backend initialized successfully")

# Global backend instance
mrblack_backend = MrBlackBackend()

@app.on_event("startup")
async def startup_event():
    """Initialize the backend on startup"""
    await mrblack_backend.initialize()

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "game": "Mr. Black's Universe",
        "description": "3D Multiverse Battle Royale with 8 Mr. Black character variants",
        "status": mrblack_backend.status,
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "mr_blacks_universe",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/characters")
async def get_mr_black_variants():
    """Get all Mr. Black character variants"""
    return {
        "variants": mrblack_backend.mr_black_variants,
        "count": len(mrblack_backend.mr_black_variants),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/companions")
async def get_sprunkie_companions():
    """Get all Sprunkie AI companions"""
    return {
        "companions": mrblack_backend.sprunkie_companions,
        "count": len(mrblack_backend.sprunkie_companions),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/dimensions")
async def get_dimensions():
    """Get all available dimensions"""
    return {
        "dimensions": mrblack_backend.dimensions,
        "count": len(mrblack_backend.dimensions),
        "timestamp": datetime.now().isoformat()
    }

@app.post("/player/create")
async def create_player(player_data: dict):
    """Create a new player"""
    try:
        player_id = player_data.get("player_id", "unknown")
        variant = player_data.get("variant", "classic")
        companion = player_data.get("companion", "sonic")
        
        if variant not in mrblack_backend.mr_black_variants:
            raise HTTPException(status_code=400, detail="Invalid Mr. Black variant")
        
        if companion not in mrblack_backend.sprunkie_companions:
            raise HTTPException(status_code=400, detail="Invalid Sprunkie companion")
        
        mrblack_backend.active_players[player_id] = {
            "variant": variant,
            "companion": companion,
            "dimension": mrblack_backend.mr_black_variants[variant]["dimension"],
            "health": 100,
            "score": 0,
            "wins": 0,
            "created_at": datetime.now().isoformat()
        }
        
        logger.info(f"🎮 Player {player_id} created with variant: {variant}")
        
        return {
            "status": "SUCCESS",
            "message": f"Player created with {mrblack_backend.mr_black_variants[variant]['name']}",
            "player_data": mrblack_backend.active_players[player_id],
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Player creation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/player/{player_id}")
async def get_player_data(player_id: str):
    """Get player data"""
    if player_id not in mrblack_backend.active_players:
        raise HTTPException(status_code=404, detail="Player not found")
    
    return {
        "player": mrblack_backend.active_players[player_id],
        "timestamp": datetime.now().isoformat()
    }

@app.post("/match/create")
async def create_match(match_data: dict):
    """Create a new battle royale match"""
    try:
        match_id = f"match_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}"
        dimension = match_data.get("dimension", random.choice(mrblack_backend.dimensions))
        max_players = match_data.get("max_players", 8)
        
        mrblack_backend.active_matches[match_id] = {
            "dimension": dimension,
            "max_players": max_players,
            "current_players": 0,
            "status": "WAITING",
            "players": [],
            "created_at": datetime.now().isoformat()
        }
        
        logger.info(f"🎯 Match {match_id} created in dimension: {dimension}")
        
        return {
            "status": "SUCCESS",
            "match_id": match_id,
            "match_data": mrblack_backend.active_matches[match_id],
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Match creation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/match/{match_id}/join")
async def join_match(match_id: str, player_data: dict):
    """Join a battle royale match"""
    try:
        if match_id not in mrblack_backend.active_matches:
            raise HTTPException(status_code=404, detail="Match not found")
        
        player_id = player_data.get("player_id")
        if player_id not in mrblack_backend.active_players:
            raise HTTPException(status_code=404, detail="Player not found")
        
        match = mrblack_backend.active_matches[match_id]
        
        if match["current_players"] >= match["max_players"]:
            raise HTTPException(status_code=400, detail="Match is full")
        
        if player_id not in match["players"]:
            match["players"].append(player_id)
            match["current_players"] += 1
            
            if match["current_players"] >= match["max_players"]:
                match["status"] = "STARTING"
        
        logger.info(f"⚔️ Player {player_id} joined match {match_id}")
        
        return {
            "status": "SUCCESS",
            "message": f"Joined match in {match['dimension']}",
            "match_data": match,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Match join error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/matches")
async def get_active_matches():
    """Get all active matches"""
    return {
        "matches": mrblack_backend.active_matches,
        "count": len(mrblack_backend.active_matches),
        "timestamp": datetime.now().isoformat()
    }

@app.post("/portal/travel")
async def portal_travel(travel_data: dict):
    """Use portal to travel between dimensions"""
    try:
        player_id = travel_data.get("player_id")
        target_dimension = travel_data.get("target_dimension")
        
        if player_id not in mrblack_backend.active_players:
            raise HTTPException(status_code=404, detail="Player not found")
        
        if target_dimension not in mrblack_backend.dimensions:
            raise HTTPException(status_code=400, detail="Invalid dimension")
        
        player = mrblack_backend.active_players[player_id]
        old_dimension = player["dimension"]
        player["dimension"] = target_dimension
        player["score"] += 10  # Bonus for dimensional travel
        
        logger.info(f"🌀 Player {player_id} traveled from {old_dimension} to {target_dimension}")
        
        return {
            "status": "SUCCESS",
            "message": f"Traveled to {target_dimension}",
            "old_dimension": old_dimension,
            "new_dimension": target_dimension,
            "player_data": player,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Portal travel error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # Get configuration from environment
    host = os.getenv("MRBLACK_HOST", "0.0.0.0")
    port = int(os.getenv("MRBLACK_PORT", "8061"))
    
    logger.info(f"🚀 Starting Mr. Black's Universe Backend on {host}:{port}")
    
    # Run the server
    uvicorn.run(
        app,
        host=host,
        port=port,
        log_level="info"
    )
