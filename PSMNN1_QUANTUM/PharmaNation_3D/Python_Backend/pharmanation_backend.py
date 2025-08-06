#!/usr/bin/env python3
# pharmanation_backend.py
# Backend service for PharmaNation 3D - Multi-faction criminal empire MMO

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import logging
from datetime import datetime
import json
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="PharmaNation 3D Backend",
    description="Backend service for PharmaNation 3D multi-faction criminal empire MMO",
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

class PharmaNationBackend:
    def __init__(self):
        self.status = "INITIALIZING"
        self.factions = {
            "street_dealers": {"name": "Street Dealers", "power": 25, "territory": 15},
            "drug_cartels": {"name": "Drug Cartels", "power": 40, "territory": 30},
            "law_enforcement": {"name": "Law Enforcement", "power": 35, "territory": 25},
            "big_pharma": {"name": "Big Pharma", "power": 50, "territory": 30}
        }
        self.active_players = {}
        self.market_data = {
            "street_price": 100,
            "wholesale_price": 75,
            "demand": 85,
            "supply": 60
        }
        
    async def initialize(self):
        """Initialize the PharmaNation backend"""
        logger.info("💊 Initializing PharmaNation 3D Backend...")
        self.status = "RUNNING"
        logger.info("✅ PharmaNation 3D Backend initialized successfully")

# Global backend instance
pharma_backend = PharmaNationBackend()

@app.on_event("startup")
async def startup_event():
    """Initialize the backend on startup"""
    await pharma_backend.initialize()

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "game": "PharmaNation 3D",
        "description": "Multi-faction criminal empire MMO with moral choice systems",
        "status": pharma_backend.status,
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "pharmanation_3d",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/factions")
async def get_factions():
    """Get all game factions"""
    return {
        "factions": pharma_backend.factions,
        "count": len(pharma_backend.factions),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/market")
async def get_market_data():
    """Get current market data"""
    return {
        "market": pharma_backend.market_data,
        "timestamp": datetime.now().isoformat()
    }

@app.post("/player/join")
async def join_game(player_data: dict):
    """Join the game"""
    try:
        player_id = player_data.get("player_id", "unknown")
        faction = player_data.get("faction", "street_dealers")
        
        if faction not in pharma_backend.factions:
            raise HTTPException(status_code=400, detail="Invalid faction")
        
        pharma_backend.active_players[player_id] = {
            "faction": faction,
            "money": 1000,
            "reputation": 0,
            "territory": 1,
            "joined_at": datetime.now().isoformat()
        }
        
        logger.info(f"🎮 Player {player_id} joined faction: {faction}")
        
        return {
            "status": "SUCCESS",
            "message": f"Joined {pharma_backend.factions[faction]['name']}",
            "player_data": pharma_backend.active_players[player_id],
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Join game error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/player/{player_id}")
async def get_player_data(player_id: str):
    """Get player data"""
    if player_id not in pharma_backend.active_players:
        raise HTTPException(status_code=404, detail="Player not found")
    
    return {
        "player": pharma_backend.active_players[player_id],
        "timestamp": datetime.now().isoformat()
    }

@app.post("/action/trade")
async def execute_trade(trade_data: dict):
    """Execute a trade action"""
    try:
        player_id = trade_data.get("player_id")
        action = trade_data.get("action", "buy")
        amount = trade_data.get("amount", 1)
        
        if player_id not in pharma_backend.active_players:
            raise HTTPException(status_code=404, detail="Player not found")
        
        player = pharma_backend.active_players[player_id]
        cost = pharma_backend.market_data["street_price"] * amount
        
        if action == "buy" and player["money"] >= cost:
            player["money"] -= cost
            player["reputation"] += amount
            message = f"Bought {amount} units for ${cost}"
        elif action == "sell":
            player["money"] += cost * 0.8  # Sell for 80% of market price
            player["reputation"] += amount * 0.5
            message = f"Sold {amount} units for ${cost * 0.8}"
        else:
            raise HTTPException(status_code=400, detail="Invalid trade or insufficient funds")
        
        logger.info(f"💰 Player {player_id} executed trade: {action} {amount} units")
        
        return {
            "status": "SUCCESS",
            "message": message,
            "player_data": player,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Trade error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # Get configuration from environment
    host = os.getenv("PHARMA_HOST", "0.0.0.0")
    port = int(os.getenv("PHARMA_PORT", "8059"))
    
    logger.info(f"🚀 Starting PharmaNation 3D Backend on {host}:{port}")
    
    # Run the server
    uvicorn.run(
        app,
        host=host,
        port=port,
        log_level="info"
    )
