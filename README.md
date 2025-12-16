# redshift-upsert-deduplication-using-glue-staging-tables-sql-merge
This repository demonstrates how to prevent duplicate records when loading data into Amazon Redshift using AWS Glue. The solution writes data to a staging table and applies SQL-based upsert logic to update existing records before final insertion. This pattern ensures idempotent loads and aligns with DEA-C01 best practices.
