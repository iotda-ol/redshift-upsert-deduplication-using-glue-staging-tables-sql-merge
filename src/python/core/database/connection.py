"""
Database Connection Module
Universal database connection manager supporting multiple data warehouses
"""

import os
from typing import Optional, Dict, Any
from abc import ABC, abstractmethod
import logging

logger = logging.getLogger(__name__)


class DatabaseConnection(ABC):
    """Abstract base class for database connections"""
    
    def __init__(self, connection_params: Dict[str, Any]):
        self.connection_params = connection_params
        self.connection = None
        
    @abstractmethod
    def connect(self):
        """Establish database connection"""
        pass
    
    @abstractmethod
    def disconnect(self):
        """Close database connection"""
        pass
    
    @abstractmethod
    def execute_query(self, query: str, params: Optional[tuple] = None):
        """Execute a query"""
        pass
    
    @abstractmethod
    def execute_many(self, query: str, data: list):
        """Execute query with multiple parameter sets"""
        pass
    
    def __enter__(self):
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()


class RedshiftConnection(DatabaseConnection):
    """Redshift database connection implementation"""
    
    def connect(self):
        """Establish connection to Redshift"""
        try:
            import psycopg2
            
            self.connection = psycopg2.connect(
                host=self.connection_params.get('host'),
                port=self.connection_params.get('port', 5439),
                database=self.connection_params.get('database'),
                user=self.connection_params.get('user'),
                password=self.connection_params.get('password')
            )
            logger.info("Successfully connected to Redshift")
        except Exception as e:
            logger.error(f"Failed to connect to Redshift: {str(e)}")
            raise
    
    def disconnect(self):
        """Close Redshift connection"""
        if self.connection:
            self.connection.close()
            logger.info("Redshift connection closed")
    
    def execute_query(self, query: str, params: Optional[tuple] = None):
        """Execute a query on Redshift"""
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params)
            
            if query.strip().upper().startswith('SELECT'):
                results = cursor.fetchall()
                cursor.close()
                return results
            else:
                self.connection.commit()
                cursor.close()
                return None
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Query execution failed: {str(e)}")
            raise
    
    def execute_many(self, query: str, data: list):
        """Execute query with multiple parameter sets"""
        try:
            cursor = self.connection.cursor()
            cursor.executemany(query, data)
            self.connection.commit()
            cursor.close()
            logger.info(f"Successfully executed batch query with {len(data)} rows")
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Batch query execution failed: {str(e)}")
            raise


class BigQueryConnection(DatabaseConnection):
    """BigQuery connection implementation"""
    
    def connect(self):
        """Establish connection to BigQuery"""
        try:
            from google.cloud import bigquery
            
            self.connection = bigquery.Client(
                project=self.connection_params.get('project_id')
            )
            logger.info("Successfully connected to BigQuery")
        except Exception as e:
            logger.error(f"Failed to connect to BigQuery: {str(e)}")
            raise
    
    def disconnect(self):
        """Close BigQuery connection"""
        if self.connection:
            self.connection.close()
            logger.info("BigQuery connection closed")
    
    def execute_query(self, query: str, params: Optional[tuple] = None):
        """Execute a query on BigQuery"""
        try:
            query_job = self.connection.query(query)
            results = query_job.result()
            return [dict(row) for row in results]
        except Exception as e:
            logger.error(f"Query execution failed: {str(e)}")
            raise
    
    def execute_many(self, query: str, data: list):
        """Execute query with multiple parameter sets"""
        logger.warning("execute_many not implemented for BigQuery")
        raise NotImplementedError("Use streaming insert or load job instead")


def get_connection(db_type: str, connection_params: Dict[str, Any]) -> DatabaseConnection:
    """
    Factory function to get appropriate database connection
    
    Args:
        db_type: Type of database (redshift, bigquery, synapse)
        connection_params: Connection parameters
        
    Returns:
        DatabaseConnection instance
    """
    connections = {
        'redshift': RedshiftConnection,
        'bigquery': BigQueryConnection,
    }
    
    connection_class = connections.get(db_type.lower())
    if not connection_class:
        raise ValueError(f"Unsupported database type: {db_type}")
    
    return connection_class(connection_params)
