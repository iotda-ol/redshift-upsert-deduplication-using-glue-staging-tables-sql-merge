"""
Test suite for database connection module
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
from src.python.core.database.connection import (
    RedshiftConnection,
    BigQueryConnection,
    get_connection
)


class TestRedshiftConnection:
    """Test Redshift connection functionality"""
    
    @patch('psycopg2.connect')
    def test_connect_success(self, mock_connect):
        """Test successful connection to Redshift"""
        connection_params = {
            'host': 'localhost',
            'port': 5439,
            'database': 'testdb',
            'user': 'admin',
            'password': 'password'
        }
        
        conn = RedshiftConnection(connection_params)
        conn.connect()
        
        mock_connect.assert_called_once_with(
            host='localhost',
            port=5439,
            database='testdb',
            user='admin',
            password='password'
        )
    
    @patch('psycopg2.connect')
    def test_execute_query_select(self, mock_connect):
        """Test executing SELECT query"""
        mock_cursor = Mock()
        mock_cursor.fetchall.return_value = [(1, 'test')]
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        connection_params = {'host': 'localhost', 'database': 'testdb'}
        conn = RedshiftConnection(connection_params)
        conn.connect()
        
        result = conn.execute_query("SELECT * FROM test")
        
        assert result == [(1, 'test')]
        mock_cursor.execute.assert_called_once()
    
    @patch('psycopg2.connect')
    def test_execute_query_insert(self, mock_connect):
        """Test executing INSERT query"""
        mock_cursor = Mock()
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        connection_params = {'host': 'localhost', 'database': 'testdb'}
        conn = RedshiftConnection(connection_params)
        conn.connect()
        
        result = conn.execute_query("INSERT INTO test VALUES (1, 'test')")
        
        assert result is None
        mock_conn.commit.assert_called_once()


class TestBigQueryConnection:
    """Test BigQuery connection functionality"""
    
    @patch('google.cloud.bigquery.Client')
    def test_connect_success(self, mock_client):
        """Test successful connection to BigQuery"""
        connection_params = {'project_id': 'test-project'}
        
        conn = BigQueryConnection(connection_params)
        conn.connect()
        
        mock_client.assert_called_once_with(project='test-project')


class TestGetConnection:
    """Test connection factory function"""
    
    def test_get_redshift_connection(self):
        """Test getting Redshift connection"""
        params = {'host': 'localhost', 'database': 'testdb'}
        conn = get_connection('redshift', params)
        
        assert isinstance(conn, RedshiftConnection)
    
    def test_get_bigquery_connection(self):
        """Test getting BigQuery connection"""
        params = {'project_id': 'test-project'}
        conn = get_connection('bigquery', params)
        
        assert isinstance(conn, BigQueryConnection)
    
    def test_unsupported_database_type(self):
        """Test error for unsupported database type"""
        with pytest.raises(ValueError, match="Unsupported database type"):
            get_connection('unsupported', {})
