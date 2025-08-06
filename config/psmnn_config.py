#!/usr/bin/env python3
"""
⚙️ PSMNN Configuration Management System
Centralized configuration for all PSMNN components with dynamic scaling
"""

import os
import json
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime
import logging

logger = logging.getLogger("PSMNNConfig")


@dataclass
class PSMNNConfiguration:
    """Master configuration for PSMNN system"""

    # System Configuration
    system_name: str = "Phoenix Spiral Mycelium Neural Network"
    version: str = "2.0.0"
    environment: str = "production"  # development, staging, production
    debug_mode: bool = False

    # Core Paths
    base_path: str = str(Path(__file__).parent.parent)
    data_path: str = "data"
    logs_path: str = "logs"
    config_path: str = "config"
    cache_path: str = "cache"

    # API Keys and Credentials
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    elevenlabs_api_key: str = ""
    stripe_secret_key: str = ""
    vercel_token: str = ""
    github_token: str = ""

    # Database Configuration
    database_url: str = "sqlite:///data/psmnn_master.db"
    redis_url: str = "redis://localhost:6379/0"

    # Neural Network Parameters
    learning_rate: float = 0.1
    evolution_threshold: float = 0.7
    max_nodes: int = 1000
    max_agents: int = 50
    auto_scale_enabled: bool = True

    # Business Intelligence Settings
    min_revenue_threshold: float = 1000.0
    target_monthly_revenue: float = 100000.0
    client_acquisition_rate: float = 0.15

    # Creative Engine Settings
    content_quality_threshold: float = 0.8
    daily_content_target: int = 10
    brand_consistency_score: float = 0.9

    # Financial Engine Settings
    risk_tolerance: float = 0.3
    investment_allocation: Dict[str, float] = None
    tax_optimization_enabled: bool = True

    # Legal Configuration
    jurisdiction: str = "Delaware"
    compliance_level: str = "high"
    auto_filing_enabled: bool = True

    # Sovereignty Settings
    health_monitoring_enabled: bool = True
    food_security_level: str = "high"
    independence_target: float = 0.85

    # Security Settings
    encryption_enabled: bool = True
    stealth_mode: bool = False
    audit_logging: bool = True

    def __post_init__(self):
        if self.investment_allocation is None:
            self.investment_allocation = {
                "crypto": 0.3,
                "stocks": 0.4,
                "real_estate": 0.2,
                "precious_metals": 0.1,
            }


class PSMNNConfigManager:
    """Configuration management system for PSMNN"""

    def __init__(self, config_file: str = "config/psmnn_config.yaml"):
        self.config_file = config_file
        self.config = PSMNNConfiguration()
        self.environment_overrides = {}

        # Create config directory if it doesn't exist
        os.makedirs(os.path.dirname(config_file), exist_ok=True)

        # Load configuration
        self.load_configuration()
        self.load_environment_variables()
        self.validate_configuration()

        logger.info("⚙️ PSMNN Configuration Manager initialized")

    def load_configuration(self):
        """Load configuration from file"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, "r") as f:
                    config_data = yaml.safe_load(f) or {}

                # Update configuration with loaded data
                for key, value in config_data.items():
                    if hasattr(self.config, key):
                        setattr(self.config, key, value)

                logger.info(f"Configuration loaded from {self.config_file}")
            else:
                # Save default configuration
                self.save_configuration()
                logger.info(f"Default configuration created at {self.config_file}")

        except Exception as e:
            logger.error(f"Failed to load configuration: {e}")

    def load_environment_variables(self):
        """Load configuration from environment variables"""
        env_mappings = {
            "PSMNN_OPENAI_API_KEY": "openai_api_key",
            "PSMNN_ANTHROPIC_API_KEY": "anthropic_api_key",
            "PSMNN_ELEVENLABS_API_KEY": "elevenlabs_api_key",
            "PSMNN_STRIPE_SECRET_KEY": "stripe_secret_key",
            "PSMNN_VERCEL_TOKEN": "vercel_token",
            "PSMNN_GITHUB_TOKEN": "github_token",
            "PSMNN_DATABASE_URL": "database_url",
            "PSMNN_REDIS_URL": "redis_url",
            "PSMNN_ENVIRONMENT": "environment",
            "PSMNN_DEBUG": "debug_mode",
        }

        for env_var, config_attr in env_mappings.items():
            env_value = os.getenv(env_var)
            if env_value:
                # Convert boolean strings
                if config_attr in [
                    "debug_mode",
                    "auto_scale_enabled",
                    "tax_optimization_enabled",
                ]:
                    env_value = env_value.lower() in ["true", "1", "yes", "on"]
                # Convert numeric strings
                elif config_attr in [
                    "learning_rate",
                    "evolution_threshold",
                    "risk_tolerance",
                ]:
                    env_value = float(env_value)
                elif config_attr in ["max_nodes", "max_agents", "daily_content_target"]:
                    env_value = int(env_value)

                setattr(self.config, config_attr, env_value)
                self.environment_overrides[config_attr] = env_value

        if self.environment_overrides:
            logger.info(
                f"Applied {len(self.environment_overrides)} environment overrides"
            )

    def validate_configuration(self):
        """Validate configuration values"""
        errors = []

        # Validate paths
        required_paths = [self.config.data_path, self.config.logs_path]
        for path in required_paths:
            full_path = os.path.join(self.config.base_path, path)
            os.makedirs(full_path, exist_ok=True)

        # Validate numeric ranges
        if not 0.0 <= self.config.learning_rate <= 1.0:
            errors.append("learning_rate must be between 0.0 and 1.0")

        if not 0.0 <= self.config.evolution_threshold <= 1.0:
            errors.append("evolution_threshold must be between 0.0 and 1.0")

        if not 0.0 <= self.config.risk_tolerance <= 1.0:
            errors.append("risk_tolerance must be between 0.0 and 1.0")

        # Validate investment allocation
        if self.config.investment_allocation:
            total_allocation = sum(self.config.investment_allocation.values())
            if abs(total_allocation - 1.0) > 0.01:
                errors.append(
                    f"investment_allocation must sum to 1.0, got {total_allocation}"
                )

        # Validate API keys in production
        if self.config.environment == "production":
            required_keys = ["openai_api_key", "anthropic_api_key"]
            for key in required_keys:
                if not getattr(self.config, key):
                    logger.warning(f"Missing API key in production: {key}")

        if errors:
            raise ValueError(f"Configuration validation failed: {'; '.join(errors)}")

        logger.info("Configuration validation passed")

    def save_configuration(self):
        """Save current configuration to file"""
        try:
            config_dict = asdict(self.config)

            with open(self.config_file, "w") as f:
                yaml.dump(config_dict, f, default_flow_style=False, indent=2)

            logger.info(f"Configuration saved to {self.config_file}")

        except Exception as e:
            logger.error(f"Failed to save configuration: {e}")

    def get_config(self) -> PSMNNConfiguration:
        """Get current configuration"""
        return self.config

    def update_config(self, updates: Dict[str, Any]):
        """Update configuration with new values"""
        for key, value in updates.items():
            if hasattr(self.config, key):
                setattr(self.config, key, value)
                logger.info(f"Updated config: {key} = {value}")
            else:
                logger.warning(f"Unknown configuration key: {key}")

        self.validate_configuration()
        self.save_configuration()

    def get_api_key(self, service: str) -> Optional[str]:
        """Get API key for specific service"""
        key_mapping = {
            "openai": self.config.openai_api_key,
            "anthropic": self.config.anthropic_api_key,
            "elevenlabs": self.config.elevenlabs_api_key,
            "stripe": self.config.stripe_secret_key,
            "vercel": self.config.vercel_token,
            "github": self.config.github_token,
        }

        return key_mapping.get(service.lower())

    def get_database_config(self) -> Dict[str, str]:
        """Get database configuration"""
        return {"url": self.config.database_url, "redis_url": self.config.redis_url}

    def get_neural_config(self) -> Dict[str, Any]:
        """Get neural network configuration"""
        return {
            "learning_rate": self.config.learning_rate,
            "evolution_threshold": self.config.evolution_threshold,
            "max_nodes": self.config.max_nodes,
            "max_agents": self.config.max_agents,
            "auto_scale_enabled": self.config.auto_scale_enabled,
        }

    def get_business_config(self) -> Dict[str, Any]:
        """Get business intelligence configuration"""
        return {
            "min_revenue_threshold": self.config.min_revenue_threshold,
            "target_monthly_revenue": self.config.target_monthly_revenue,
            "client_acquisition_rate": self.config.client_acquisition_rate,
        }

    def get_financial_config(self) -> Dict[str, Any]:
        """Get financial engine configuration"""
        return {
            "risk_tolerance": self.config.risk_tolerance,
            "investment_allocation": self.config.investment_allocation,
            "tax_optimization_enabled": self.config.tax_optimization_enabled,
        }

    def scale_configuration(self, revenue_multiplier: float):
        """Dynamically scale configuration based on revenue growth"""
        # Scale targets based on revenue growth
        self.config.target_monthly_revenue *= revenue_multiplier
        self.config.daily_content_target = int(
            self.config.daily_content_target * min(revenue_multiplier, 2.0)
        )

        # Increase system capacity
        if revenue_multiplier > 1.5:
            self.config.max_nodes = min(self.config.max_nodes * 2, 2000)
            self.config.max_agents = min(self.config.max_agents * 2, 100)

        # Adjust learning parameters for stability at scale
        if revenue_multiplier > 2.0:
            self.config.learning_rate *= 0.9  # Slower learning for stability
            self.config.evolution_threshold *= 1.1  # Higher threshold for changes

        self.save_configuration()
        logger.info(f"Configuration scaled by factor {revenue_multiplier:.2f}")

    def export_config_for_deployment(self, deployment_type: str) -> Dict[str, Any]:
        """Export configuration for specific deployment"""
        base_config = asdict(self.config)

        if deployment_type == "vercel":
            # Vercel-specific configuration
            return {
                "PSMNN_ENVIRONMENT": base_config["environment"],
                "PSMNN_OPENAI_API_KEY": base_config["openai_api_key"],
                "PSMNN_ANTHROPIC_API_KEY": base_config["anthropic_api_key"],
                "PSMNN_DATABASE_URL": base_config["database_url"],
                "PSMNN_REDIS_URL": base_config["redis_url"],
            }

        elif deployment_type == "docker":
            # Docker-specific configuration
            return {
                "environment": base_config,
                "volumes": [
                    f"{base_config['data_path']}:/app/data",
                    f"{base_config['logs_path']}:/app/logs",
                ],
                "ports": ["8000:8000", "8050:8050"],
            }

        return base_config


# Global configuration instance
config_manager = PSMNNConfigManager()


def get_config() -> PSMNNConfiguration:
    """Get global configuration instance"""
    return config_manager.get_config()


def update_config(updates: Dict[str, Any]):
    """Update global configuration"""
    config_manager.update_config(updates)


def get_api_key(service: str) -> Optional[str]:
    """Get API key for service"""
    return config_manager.get_api_key(service)


if __name__ == "__main__":
    # Test configuration system
    config = get_config()
    print(f"🔧 PSMNN Configuration System")
    print(f"Version: {config.version}")
    print(f"Environment: {config.environment}")
    print(f"Base Path: {config.base_path}")
    print(f"Auto Scale: {config.auto_scale_enabled}")
