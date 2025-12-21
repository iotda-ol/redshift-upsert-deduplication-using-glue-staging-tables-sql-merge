"""
Data Transformation Scripts
Reusable transformation functions for Glue jobs
"""

from pyspark.sql import DataFrame
from pyspark.sql.functions import col, when, regexp_replace, trim, upper, lower, to_timestamp
from pyspark.sql.types import StringType, IntegerType, DoubleType, TimestampType
import logging

logger = logging.getLogger(__name__)


def clean_string_columns(df: DataFrame, columns: list) -> DataFrame:
    """
    Clean string columns by trimming whitespace and handling nulls
    
    Args:
        df: Input DataFrame
        columns: List of column names to clean
        
    Returns:
        DataFrame with cleaned columns
    """
    logger.info(f"Cleaning string columns: {columns}")
    
    for column in columns:
        if column in df.columns:
            df = df.withColumn(column, trim(col(column)))
            df = df.withColumn(
                column,
                when(col(column) == "", None).otherwise(col(column))
            )
    
    return df


def standardize_case(df: DataFrame, columns: list, case_type: str = "upper") -> DataFrame:
    """
    Standardize case for string columns
    
    Args:
        df: Input DataFrame
        columns: List of column names
        case_type: 'upper' or 'lower'
        
    Returns:
        DataFrame with standardized case
    """
    logger.info(f"Standardizing case to {case_type} for columns: {columns}")
    
    case_func = upper if case_type == "upper" else lower
    
    for column in columns:
        if column in df.columns:
            df = df.withColumn(column, case_func(col(column)))
    
    return df


def remove_special_characters(df: DataFrame, columns: list, pattern: str = "[^a-zA-Z0-9 ]") -> DataFrame:
    """
    Remove special characters from string columns
    
    Args:
        df: Input DataFrame
        columns: List of column names
        pattern: Regex pattern to remove
        
    Returns:
        DataFrame with cleaned columns
    """
    logger.info(f"Removing special characters from columns: {columns}")
    
    for column in columns:
        if column in df.columns:
            df = df.withColumn(
                column,
                regexp_replace(col(column), pattern, "")
            )
    
    return df


def cast_columns(df: DataFrame, column_types: dict) -> DataFrame:
    """
    Cast columns to specified types
    
    Args:
        df: Input DataFrame
        column_types: Dictionary mapping column names to types
                     Example: {'age': 'integer', 'salary': 'double'}
        
    Returns:
        DataFrame with casted columns
    """
    logger.info(f"Casting columns: {column_types}")
    
    type_mapping = {
        'string': StringType(),
        'integer': IntegerType(),
        'double': DoubleType(),
        'timestamp': TimestampType()
    }
    
    for column, type_str in column_types.items():
        if column in df.columns:
            spark_type = type_mapping.get(type_str.lower())
            if spark_type:
                df = df.withColumn(column, col(column).cast(spark_type))
            else:
                logger.warning(f"Unknown type: {type_str}")
    
    return df


def parse_timestamps(df: DataFrame, columns: list, format: str = "yyyy-MM-dd HH:mm:ss") -> DataFrame:
    """
    Parse timestamp columns
    
    Args:
        df: Input DataFrame
        columns: List of timestamp column names
        format: Timestamp format string
        
    Returns:
        DataFrame with parsed timestamps
    """
    logger.info(f"Parsing timestamp columns: {columns}")
    
    for column in columns:
        if column in df.columns:
            df = df.withColumn(
                column,
                to_timestamp(col(column), format)
            )
    
    return df


def filter_null_keys(df: DataFrame, key_columns: list) -> DataFrame:
    """
    Filter out rows where any key column is null
    
    Args:
        df: Input DataFrame
        key_columns: List of key column names
        
    Returns:
        Filtered DataFrame
    """
    logger.info(f"Filtering null values in key columns: {key_columns}")
    
    original_count = df.count()
    
    for column in key_columns:
        if column in df.columns:
            df = df.filter(col(column).isNotNull())
    
    filtered_count = df.count()
    removed = original_count - filtered_count
    
    logger.info(f"Filtered out {removed} rows with null keys")
    
    return df


def add_audit_columns(df: DataFrame) -> DataFrame:
    """
    Add audit columns (created_at, updated_at)
    
    Args:
        df: Input DataFrame
        
    Returns:
        DataFrame with audit columns
    """
    from pyspark.sql.functions import current_timestamp
    
    logger.info("Adding audit columns")
    
    if 'created_at' not in df.columns:
        df = df.withColumn('created_at', current_timestamp())
    
    df = df.withColumn('updated_at', current_timestamp())
    
    return df
