"""
Query Builder Module
Universal SQL query builder for upsert and deduplication operations
"""

from typing import List, Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class QueryBuilder:
    """Build SQL queries for various operations"""
    
    def __init__(self, db_type: str = "redshift"):
        self.db_type = db_type.lower()
        
    def build_create_staging_table(
        self,
        staging_table: str,
        source_table: str,
        columns: Optional[List[str]] = None
    ) -> str:
        """
        Build CREATE TABLE query for staging table
        
        Args:
            staging_table: Name of staging table
            source_table: Name of source table to copy structure from
            columns: Optional list of columns to include
            
        Returns:
            SQL query string
        """
        if columns:
            columns_str = ", ".join(columns)
            query = f"""
            CREATE TABLE IF NOT EXISTS {staging_table} AS
            SELECT {columns_str}
            FROM {source_table}
            WHERE 1=0;
            """
        else:
            query = f"""
            CREATE TABLE IF NOT EXISTS {staging_table} (LIKE {source_table});
            """
        
        logger.info(f"Built create staging table query for {staging_table}")
        return query.strip()
    
    def build_upsert_query(
        self,
        target_table: str,
        staging_table: str,
        primary_keys: List[str],
        columns: List[str]
    ) -> str:
        """
        Build MERGE/UPSERT query
        
        Args:
            target_table: Target table name
            staging_table: Staging table name
            primary_keys: List of primary key columns
            columns: List of all columns
            
        Returns:
            SQL query string
        """
        if self.db_type == "redshift":
            return self._build_redshift_upsert(
                target_table, staging_table, primary_keys, columns
            )
        elif self.db_type == "bigquery":
            return self._build_bigquery_merge(
                target_table, staging_table, primary_keys, columns
            )
        else:
            raise ValueError(f"Unsupported database type: {self.db_type}")
    
    def _build_redshift_upsert(
        self,
        target_table: str,
        staging_table: str,
        primary_keys: List[str],
        columns: List[str]
    ) -> str:
        """Build Redshift-specific upsert using DELETE + INSERT"""
        
        # Build join condition on primary keys
        join_conditions = " AND ".join([
            f"t.{pk} = s.{pk}" for pk in primary_keys
        ])
        
        # Build column list
        columns_str = ", ".join(columns)
        
        query = f"""
        BEGIN TRANSACTION;
        
        -- Delete existing records that match staging data
        DELETE FROM {target_table}
        USING {staging_table}
        WHERE {join_conditions};
        
        -- Insert all records from staging
        INSERT INTO {target_table} ({columns_str})
        SELECT {columns_str}
        FROM {staging_table};
        
        END TRANSACTION;
        """
        
        logger.info(f"Built Redshift upsert query for {target_table}")
        return query.strip()
    
    def _build_bigquery_merge(
        self,
        target_table: str,
        staging_table: str,
        primary_keys: List[str],
        columns: List[str]
    ) -> str:
        """Build BigQuery MERGE statement"""
        
        # Build join condition
        join_conditions = " AND ".join([
            f"T.{pk} = S.{pk}" for pk in primary_keys
        ])
        
        # Build UPDATE SET clause
        update_columns = [col for col in columns if col not in primary_keys]
        update_set = ", ".join([f"T.{col} = S.{col}" for col in update_columns])
        
        # Build INSERT clause
        columns_str = ", ".join(columns)
        values_str = ", ".join([f"S.{col}" for col in columns])
        
        query = f"""
        MERGE {target_table} T
        USING {staging_table} S
        ON {join_conditions}
        WHEN MATCHED THEN
            UPDATE SET {update_set}
        WHEN NOT MATCHED THEN
            INSERT ({columns_str})
            VALUES ({values_str});
        """
        
        logger.info(f"Built BigQuery merge query for {target_table}")
        return query.strip()
    
    def build_deduplication_query(
        self,
        table_name: str,
        primary_keys: List[str],
        order_column: str,
        order_desc: bool = True
    ) -> str:
        """
        Build query to deduplicate records in a table
        
        Args:
            table_name: Name of table to deduplicate
            primary_keys: Columns that define uniqueness
            order_column: Column to use for ordering (e.g., timestamp)
            order_desc: Whether to order descending (keep latest)
            
        Returns:
            SQL query string
        """
        if self.db_type == "redshift":
            return self._build_redshift_dedup(
                table_name, primary_keys, order_column, order_desc
            )
        elif self.db_type == "bigquery":
            return self._build_bigquery_dedup(
                table_name, primary_keys, order_column, order_desc
            )
        else:
            raise ValueError(f"Unsupported database type: {self.db_type}")
    
    def _build_redshift_dedup(
        self,
        table_name: str,
        primary_keys: List[str],
        order_column: str,
        order_desc: bool
    ) -> str:
        """Build Redshift deduplication using window functions"""
        
        partition_by = ", ".join(primary_keys)
        order_direction = "DESC" if order_desc else "ASC"
        
        query = f"""
        DELETE FROM {table_name}
        WHERE ctid IN (
            SELECT ctid
            FROM (
                SELECT ctid,
                       ROW_NUMBER() OVER (
                           PARTITION BY {partition_by}
                           ORDER BY {order_column} {order_direction}
                       ) as rn
                FROM {table_name}
            ) t
            WHERE rn > 1
        );
        """
        
        logger.info(f"Built Redshift deduplication query for {table_name}")
        return query.strip()
    
    def _build_bigquery_dedup(
        self,
        table_name: str,
        primary_keys: List[str],
        order_column: str,
        order_desc: bool
    ) -> str:
        """Build BigQuery deduplication using window functions"""
        
        partition_by = ", ".join(primary_keys)
        order_direction = "DESC" if order_desc else "ASC"
        
        query = f"""
        DELETE FROM {table_name}
        WHERE TRUE
        AND NOT (
            ROW_NUMBER() OVER (
                PARTITION BY {partition_by}
                ORDER BY {order_column} {order_direction}
            ) = 1
        );
        """
        
        logger.info(f"Built BigQuery deduplication query for {table_name}")
        return query.strip()
