"""
Test suite for query builder module
"""

import pytest
from src.python.core.database.query_builder import QueryBuilder


class TestQueryBuilder:
    """Test query builder functionality"""
    
    def test_create_staging_table_with_columns(self):
        """Test creating staging table with specific columns"""
        qb = QueryBuilder('redshift')
        
        query = qb.build_create_staging_table(
            staging_table='users_staging',
            source_table='users',
            columns=['id', 'name', 'email']
        )
        
        assert 'CREATE TABLE IF NOT EXISTS users_staging' in query
        assert 'id, name, email' in query
        assert 'FROM users' in query
        assert 'WHERE 1=0' in query
    
    def test_create_staging_table_like(self):
        """Test creating staging table with LIKE"""
        qb = QueryBuilder('redshift')
        
        query = qb.build_create_staging_table(
            staging_table='users_staging',
            source_table='users'
        )
        
        assert 'CREATE TABLE IF NOT EXISTS users_staging' in query
        assert 'LIKE users' in query
    
    def test_redshift_upsert_query(self):
        """Test Redshift upsert query generation"""
        qb = QueryBuilder('redshift')
        
        query = qb.build_upsert_query(
            target_table='users',
            staging_table='users_staging',
            primary_keys=['id'],
            columns=['id', 'name', 'email']
        )
        
        assert 'BEGIN TRANSACTION' in query
        assert 'DELETE FROM users' in query
        assert 'USING users_staging' in query
        assert 't.id = s.id' in query
        assert 'INSERT INTO users' in query
        assert 'END TRANSACTION' in query
    
    def test_bigquery_merge_query(self):
        """Test BigQuery MERGE query generation"""
        qb = QueryBuilder('bigquery')
        
        query = qb.build_upsert_query(
            target_table='users',
            staging_table='users_staging',
            primary_keys=['id'],
            columns=['id', 'name', 'email']
        )
        
        assert 'MERGE users T' in query
        assert 'USING users_staging S' in query
        assert 'T.id = S.id' in query
        assert 'WHEN MATCHED THEN' in query
        assert 'UPDATE SET' in query
        assert 'WHEN NOT MATCHED THEN' in query
        assert 'INSERT' in query
    
    def test_redshift_deduplication_query(self):
        """Test Redshift deduplication query"""
        qb = QueryBuilder('redshift')
        
        query = qb.build_deduplication_query(
            table_name='users',
            primary_keys=['id'],
            order_column='updated_at',
            order_desc=True
        )
        
        assert 'DELETE FROM users' in query
        assert 'ROW_NUMBER() OVER' in query
        assert 'PARTITION BY id' in query
        assert 'ORDER BY updated_at DESC' in query
        assert 'rn > 1' in query
    
    def test_unsupported_database_type(self):
        """Test error for unsupported database"""
        qb = QueryBuilder('unsupported')
        
        with pytest.raises(ValueError, match="Unsupported database type"):
            qb.build_upsert_query('t1', 't2', ['id'], ['id', 'name'])
