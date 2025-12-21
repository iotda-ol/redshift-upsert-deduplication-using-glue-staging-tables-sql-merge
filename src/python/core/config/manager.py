"""
Configuration Manager Module
Centralized configuration management for the application
"""

import os
import json
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class ConfigManager:
    """Manage application configuration from various sources"""
    
    def __init__(self, config_path: Optional[str] = None, environment: str = "dev"):
        """
        Initialize configuration manager
        
        Args:
            config_path: Path to configuration file
            environment: Environment name (dev, staging, prod)
        """
        self.environment = environment
        self.config_path = config_path or self._get_default_config_path()
        self.config = self._load_config()
        logger.info(f"Initialized ConfigManager for environment: {environment}")
    
    def _get_default_config_path(self) -> str:
        """Get default configuration path"""
        base_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        return os.path.join(base_path, '..', '..', 'config', f'{self.environment}.json')
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file and environment variables"""
        config = {}
        
        # Load from file if exists
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r') as f:
                    config = json.load(f)
                logger.info(f"Loaded configuration from {self.config_path}")
            except Exception as e:
                logger.warning(f"Failed to load config file: {str(e)}")
        
        # Override with environment variables
        config = self._merge_env_vars(config)
        
        return config
    
    def _merge_env_vars(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Merge environment variables into configuration"""
        env_mapping = {
            'AWS_REGION': ['aws', 'region'],
            'AWS_S3_BUCKET': ['aws', 's3', 'bucket'],
            'REDSHIFT_HOST': ['redshift', 'host'],
            'REDSHIFT_PORT': ['redshift', 'port'],
            'REDSHIFT_DATABASE': ['redshift', 'database'],
            'REDSHIFT_USER': ['redshift', 'user'],
            'REDSHIFT_PASSWORD': ['redshift', 'password'],
            'GCP_PROJECT_ID': ['gcp', 'project_id'],
            'GCP_REGION': ['gcp', 'region'],
            'GCS_BUCKET': ['gcp', 'storage', 'bucket'],
        }
        
        for env_var, config_path in env_mapping.items():
            value = os.getenv(env_var)
            if value:
                self._set_nested_value(config, config_path, value)
        
        return config
    
    def _set_nested_value(self, config: Dict[str, Any], path: list, value: Any):
        """Set a nested value in configuration dictionary"""
        for key in path[:-1]:
            config = config.setdefault(key, {})
        config[path[-1]] = value
    
    def get(self, *keys, default=None) -> Any:
        """
        Get configuration value by key path
        
        Args:
            *keys: Variable length key path
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        value = self.config
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
                if value is None:
                    return default
            else:
                return default
        return value
    
    def get_database_config(self, db_type: str = "redshift") -> Dict[str, Any]:
        """
        Get database configuration
        
        Args:
            db_type: Database type (redshift, bigquery, etc.)
            
        Returns:
            Database configuration dictionary
        """
        return self.get(db_type, default={})
    
    def get_storage_config(self, storage_type: str = "s3") -> Dict[str, Any]:
        """
        Get storage configuration
        
        Args:
            storage_type: Storage type (s3, gcs, azure)
            
        Returns:
            Storage configuration dictionary
        """
        if storage_type == "s3":
            return self.get('aws', 's3', default={})
        elif storage_type == "gcs":
            return self.get('gcp', 'storage', default={})
        else:
            return {}
    
    def set(self, *keys, value: Any):
        """
        Set configuration value
        
        Args:
            *keys: Variable length key path
            value: Value to set
        """
        self._set_nested_value(self.config, list(keys), value)
    
    def save(self, path: Optional[str] = None):
        """
        Save configuration to file
        
        Args:
            path: Optional path to save to (defaults to config_path)
        """
        save_path = path or self.config_path
        
        try:
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            with open(save_path, 'w') as f:
                json.dump(self.config, f, indent=2)
            logger.info(f"Saved configuration to {save_path}")
        except Exception as e:
            logger.error(f"Failed to save configuration: {str(e)}")
            raise


# Singleton instance
_config_manager = None


def get_config_manager(config_path: Optional[str] = None, environment: str = "dev") -> ConfigManager:
    """
    Get or create ConfigManager singleton instance
    
    Args:
        config_path: Path to configuration file
        environment: Environment name
        
    Returns:
        ConfigManager instance
    """
    global _config_manager
    if _config_manager is None:
        _config_manager = ConfigManager(config_path, environment)
    return _config_manager
