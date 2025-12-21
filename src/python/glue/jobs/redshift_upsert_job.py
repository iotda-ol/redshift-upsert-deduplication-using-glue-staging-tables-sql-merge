"""
AWS Glue ETL Job for Redshift Upsert with Deduplication
This job reads data from S3, deduplicates it, and performs an upsert into Redshift
"""

import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pysglue.context import GlueContext
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import Window
from pyspark.sql.functions import row_number, col
import logging

# Initialize logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Get job parameters
args = getResolvedOptions(
    sys.argv,
    [
        'JOB_NAME',
        'S3_INPUT_PATH',
        'S3_STAGING_PATH',
        'REDSHIFT_CONNECTION',
        'TARGET_TABLE',
        'STAGING_TABLE',
        'PRIMARY_KEYS',
        'TEMP_DIR'
    ]
)

# Initialize Spark and Glue contexts
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

logger.info(f"Starting Glue job: {args['JOB_NAME']}")


def deduplicate_data(df, primary_keys, order_column='updated_at'):
    """
    Deduplicate DataFrame based on primary keys
    
    Args:
        df: Input DataFrame
        primary_keys: List of columns that define uniqueness
        order_column: Column to use for ordering (keep latest)
        
    Returns:
        Deduplicated DataFrame
    """
    logger.info(f"Deduplicating data on keys: {primary_keys}")
    
    # Parse primary keys
    key_columns = [k.strip() for k in primary_keys.split(',')]
    
    # Create window specification
    window_spec = Window.partitionBy(*key_columns).orderBy(col(order_column).desc())
    
    # Add row number and filter
    df_deduped = df.withColumn("row_num", row_number().over(window_spec)) \
                   .filter(col("row_num") == 1) \
                   .drop("row_num")
    
    original_count = df.count()
    deduped_count = df_deduped.count()
    duplicates_removed = original_count - deduped_count
    
    logger.info(f"Deduplication complete. Original: {original_count}, "
                f"After: {deduped_count}, Removed: {duplicates_removed}")
    
    return df_deduped


def load_to_staging(df, staging_table, connection, temp_dir):
    """
    Load data to Redshift staging table
    
    Args:
        df: DataFrame to load
        staging_table: Name of staging table
        connection: Redshift connection name
        temp_dir: S3 temp directory for staging
    """
    logger.info(f"Loading data to staging table: {staging_table}")
    
    # Write to Redshift staging table
    df.write \
        .format("jdbc") \
        .option("url", connection) \
        .option("dbtable", staging_table) \
        .option("tempdir", temp_dir) \
        .mode("overwrite") \
        .save()
    
    logger.info(f"Successfully loaded {df.count()} rows to staging table")


def execute_upsert(connection, target_table, staging_table, primary_keys, columns):
    """
    Execute upsert from staging to target table
    
    Args:
        connection: Redshift connection
        target_table: Target table name
        staging_table: Staging table name
        primary_keys: Primary key columns
        columns: All columns to upsert
    """
    logger.info(f"Executing upsert from {staging_table} to {target_table}")
    
    key_columns = [k.strip() for k in primary_keys.split(',')]
    all_columns = [c.strip() for c in columns.split(',')]
    
    # Build join condition
    join_conditions = " AND ".join([f"t.{k} = s.{k}" for k in key_columns])
    
    # Build columns list
    columns_str = ", ".join(all_columns)
    
    # Upsert SQL
    upsert_sql = f"""
    BEGIN TRANSACTION;
    
    DELETE FROM {target_table}
    USING {staging_table} s
    WHERE {join_conditions};
    
    INSERT INTO {target_table} ({columns_str})
    SELECT {columns_str}
    FROM {staging_table};
    
    END TRANSACTION;
    """
    
    # Execute via Spark SQL or JDBC
    logger.info("Executing upsert SQL")
    spark.read \
        .format("jdbc") \
        .option("url", connection) \
        .option("query", upsert_sql) \
        .load()
    
    logger.info("Upsert completed successfully")


# Main ETL logic
try:
    # Read data from S3
    logger.info(f"Reading data from: {args['S3_INPUT_PATH']}")
    input_df = spark.read \
        .format("parquet") \
        .load(args['S3_INPUT_PATH'])
    
    logger.info(f"Read {input_df.count()} rows from S3")
    
    # Deduplicate data
    deduped_df = deduplicate_data(input_df, args['PRIMARY_KEYS'])
    
    # Write deduplicated data to staging S3 location
    logger.info(f"Writing deduplicated data to: {args['S3_STAGING_PATH']}")
    deduped_df.write \
        .format("parquet") \
        .mode("overwrite") \
        .save(args['S3_STAGING_PATH'])
    
    # Load to Redshift staging table
    load_to_staging(
        deduped_df,
        args['STAGING_TABLE'],
        args['REDSHIFT_CONNECTION'],
        args['TEMP_DIR']
    )
    
    # Get all columns from DataFrame
    all_columns = ','.join(deduped_df.columns)
    
    # Execute upsert
    execute_upsert(
        args['REDSHIFT_CONNECTION'],
        args['TARGET_TABLE'],
        args['STAGING_TABLE'],
        args['PRIMARY_KEYS'],
        all_columns
    )
    
    logger.info("Glue job completed successfully")
    
except Exception as e:
    logger.error(f"Job failed with error: {str(e)}")
    raise

finally:
    # Commit job
    job.commit()
