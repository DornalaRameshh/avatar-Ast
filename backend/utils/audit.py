"""
Audit Logging
Comprehensive audit trail for all API operations
"""

import logging
import json
from datetime import datetime
from typing import Dict, Any, Optional
import os


class AuditLogger:
    """Structured audit logging for security and compliance"""
    
    def __init__(self, log_dir: str = "./logs"):
        self.log_dir = log_dir
        self.ensure_log_directory()
        
        # Configure audit logger
        self.logger = logging.getLogger("audit")
        self.logger.setLevel(logging.INFO)
        
        # File handler for audit logs
        audit_file = os.path.join(log_dir, "audit.log")
        handler = logging.FileHandler(audit_file)
        handler.setLevel(logging.INFO)
        
        # JSON formatter for structured logs
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        
        self.logger.addHandler(handler)
    
    def ensure_log_directory(self):
        """Ensure log directory exists"""
        os.makedirs(self.log_dir, exist_ok=True)
    
    def log_query(
        self,
        request_id: str,
        user_id: str,
        question: str,
        answer: str,
        confidence: float,
        source: str,
        agent_path: list,
        duration_ms: float
    ):
        """Log user query and response"""
        log_entry = {
            "event": "QUERY_PROCESSED",
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "question_length": len(question),
            "question_preview": question[:100],
            "answer_length": len(answer),
            "confidence": confidence,
            "source": source,
            "agent_path_length": len(agent_path),
            "duration_ms": duration_ms
        }
        
        self.logger.info(json.dumps(log_entry))
    
    def log_feedback(
        self,
        feedback_id: str,
        query_id: str,
        user_id: str,
        rating: int,
        was_helpful: bool,
        feedback_text: Optional[str] = None
    ):
        """Log user feedback"""
        log_entry = {
            "event": "FEEDBACK_RECEIVED",
            "feedback_id": feedback_id,
            "query_id": query_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "rating": rating,
            "helpful": was_helpful,
            "has_text": feedback_text is not None
        }
        
        self.logger.info(json.dumps(log_entry))
    
    def log_session_created(
        self,
        session_id: str,
        user_id: str,
        api_key: Optional[str] = None
    ):
        """Log session creation"""
        log_entry = {
            "event": "SESSION_CREATED",
            "session_id": session_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "api_key_present": api_key is not None
        }
        
        self.logger.info(json.dumps(log_entry))
    
    def log_session_closed(
        self,
        session_id: str,
        user_id: str,
        query_count: int,
        duration_seconds: float
    ):
        """Log session closure"""
        log_entry = {
            "event": "SESSION_CLOSED",
            "session_id": session_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "total_queries": query_count,
            "session_duration_seconds": duration_seconds
        }
        
        self.logger.info(json.dumps(log_entry))
    
    def log_rate_limit_exceeded(
        self,
        request_id: str,
        user_ip: str,
        limit_type: str,
        current_count: int,
        limit: int
    ):
        """Log rate limit violations"""
        log_entry = {
            "event": "RATE_LIMIT_EXCEEDED",
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_ip": user_ip,
            "limit_type": limit_type,
            "current_count": current_count,
            "limit": limit,
            "severity": "WARNING"
        }
        
        self.logger.warning(json.dumps(log_entry))
    
    def log_api_key_invalid(
        self,
        request_id: str,
        user_ip: str,
        attempted_key: Optional[str] = None,
        endpoint: Optional[str] = None
    ):
        """Log invalid API key attempts"""
        log_entry = {
            "event": "INVALID_API_KEY",
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_ip": user_ip,
            "key_present": attempted_key is not None,
            "key_length": len(attempted_key) if attempted_key else 0,
            "endpoint": endpoint,
            "severity": "WARNING"
        }
        
        self.logger.warning(json.dumps(log_entry))
    
    def log_error(
        self,
        request_id: str,
        endpoint: str,
        error_code: str,
        error_message: str,
        user_id: Optional[str] = None,
        user_ip: Optional[str] = None
    ):
        """Log API errors"""
        log_entry = {
            "event": "API_ERROR",
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "endpoint": endpoint,
            "error_code": error_code,
            "error_message": error_message,
            "user_id": user_id,
            "user_ip": user_ip,
            "severity": "ERROR"
        }
        
        self.logger.error(json.dumps(log_entry))
    
    def log_suspicious_activity(
        self,
        request_id: str,
        user_ip: str,
        activity_type: str,
        details: Dict[str, Any],
        user_id: Optional[str] = None
    ):
        """Log suspicious activities"""
        log_entry = {
            "event": "SUSPICIOUS_ACTIVITY",
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_ip": user_ip,
            "activity_type": activity_type,
            "user_id": user_id,
            "details": details,
            "severity": "WARNING"
        }
        
        self.logger.warning(json.dumps(log_entry))
    
    def log_data_access(
        self,
        request_id: str,
        user_id: str,
        resource: str,
        operation: str,
        success: bool
    ):
        """Log data access for compliance"""
        log_entry = {
            "event": "DATA_ACCESS",
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "resource": resource,
            "operation": operation,
            "success": success
        }
        
        self.logger.info(json.dumps(log_entry))


# Global audit logger instance
audit_logger = AuditLogger()
