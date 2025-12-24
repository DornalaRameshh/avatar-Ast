"""
Configuration Settings
Centralized configuration management using Pydantic
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    app_name: str = "Avatar AI Assistant"
    environment: str = "development"
    debug: bool = False
    log_level: str = "INFO"
    
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_reload: bool = True
    cors_origins: str = "http://localhost:3000,http://localhost:8000"
    
    # LLM API Keys
    cerebras_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    anam_api_key: Optional[str] = None
    mem0_api_key: Optional[str] = None
    
    # ChromaDB Configuration
    chroma_db_path: str = "./data/chromadb"
    chroma_db_host: str = "localhost"
    chroma_db_port: int = 8001
    
    # RAG Configuration
    chunk_size: int = 800
    chunk_overlap: int = 100
    top_k_results: int = 4
    similarity_threshold: float = 0.7
    embedding_model: str = "all-MiniLM-L6-v2"
    
    # LLM Configuration
    cerebras_model: str = "llama3.1-8b"
    cerebras_temperature: float = 0.3
    cerebras_max_tokens: int = 500
    
    # Memory Configuration
    memory_retention_days: int = 7
    memory_storage_path: str = "./data/memory"
    
    # Security
    secret_key: str = "your_secret_key_here_min_32_characters_long"
    api_key_header: str = "X-API-Key"
    session_timeout: int = 30
    
    # Rate Limiting
    rate_limit_per_minute: int = 20
    rate_limit_per_hour: int = 100
    
    # Anam AI Configuration
    anam_avatar_id: str = "professional_assistant"
    anam_voice_profile: str = "professional"
    anam_speech_rate: float = 1.0
    anam_language: str = "en-US"
    
    # Feature Flags
    enable_voice_mode: bool = True
    enable_memory: bool = True
    enable_cache: bool = True
    enable_metrics: bool = True
    enable_audit_log: bool = True
    
    # Paths
    knowledge_path: str = "./knowledge"
    logs_path: str = "./logs"
    
    # Additional settings
    metrics_port: int = 9090
    audit_log_path: str = "./logs/audit.log"
    cache_ttl: int = 3600
    auto_reload: bool = True
    test_mode: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
