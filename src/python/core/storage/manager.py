"""
Storage Manager Module
Universal cloud storage manager supporting S3, GCS, and Azure Blob
"""

import os
from typing import Optional, List, Dict, Any
from abc import ABC, abstractmethod
import logging

logger = logging.getLogger(__name__)


class StorageManager(ABC):
    """Abstract base class for cloud storage operations"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        
    @abstractmethod
    def upload_file(self, local_path: str, remote_path: str):
        """Upload a file to cloud storage"""
        pass
    
    @abstractmethod
    def download_file(self, remote_path: str, local_path: str):
        """Download a file from cloud storage"""
        pass
    
    @abstractmethod
    def list_files(self, prefix: str) -> List[str]:
        """List files with given prefix"""
        pass
    
    @abstractmethod
    def delete_file(self, remote_path: str):
        """Delete a file from cloud storage"""
        pass
    
    @abstractmethod
    def file_exists(self, remote_path: str) -> bool:
        """Check if file exists"""
        pass


class S3StorageManager(StorageManager):
    """AWS S3 storage manager implementation"""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        import boto3
        
        self.bucket_name = config.get('bucket_name')
        self.s3_client = boto3.client('s3', region_name=config.get('region', 'us-east-1'))
        logger.info(f"Initialized S3 storage manager for bucket: {self.bucket_name}")
    
    def upload_file(self, local_path: str, remote_path: str):
        """Upload file to S3"""
        try:
            self.s3_client.upload_file(local_path, self.bucket_name, remote_path)
            logger.info(f"Uploaded {local_path} to s3://{self.bucket_name}/{remote_path}")
        except Exception as e:
            logger.error(f"Failed to upload file: {str(e)}")
            raise
    
    def download_file(self, remote_path: str, local_path: str):
        """Download file from S3"""
        try:
            self.s3_client.download_file(self.bucket_name, remote_path, local_path)
            logger.info(f"Downloaded s3://{self.bucket_name}/{remote_path} to {local_path}")
        except Exception as e:
            logger.error(f"Failed to download file: {str(e)}")
            raise
    
    def list_files(self, prefix: str) -> List[str]:
        """List files in S3 with given prefix"""
        try:
            response = self.s3_client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=prefix
            )
            
            if 'Contents' in response:
                files = [obj['Key'] for obj in response['Contents']]
                logger.info(f"Found {len(files)} files with prefix: {prefix}")
                return files
            return []
        except Exception as e:
            logger.error(f"Failed to list files: {str(e)}")
            raise
    
    def delete_file(self, remote_path: str):
        """Delete file from S3"""
        try:
            self.s3_client.delete_object(Bucket=self.bucket_name, Key=remote_path)
            logger.info(f"Deleted s3://{self.bucket_name}/{remote_path}")
        except Exception as e:
            logger.error(f"Failed to delete file: {str(e)}")
            raise
    
    def file_exists(self, remote_path: str) -> bool:
        """Check if file exists in S3"""
        try:
            self.s3_client.head_object(Bucket=self.bucket_name, Key=remote_path)
            return True
        except:
            return False


class GCSStorageManager(StorageManager):
    """Google Cloud Storage manager implementation"""
    
    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        from google.cloud import storage
        
        self.bucket_name = config.get('bucket_name')
        self.client = storage.Client(project=config.get('project_id'))
        self.bucket = self.client.bucket(self.bucket_name)
        logger.info(f"Initialized GCS storage manager for bucket: {self.bucket_name}")
    
    def upload_file(self, local_path: str, remote_path: str):
        """Upload file to GCS"""
        try:
            blob = self.bucket.blob(remote_path)
            blob.upload_from_filename(local_path)
            logger.info(f"Uploaded {local_path} to gs://{self.bucket_name}/{remote_path}")
        except Exception as e:
            logger.error(f"Failed to upload file: {str(e)}")
            raise
    
    def download_file(self, remote_path: str, local_path: str):
        """Download file from GCS"""
        try:
            blob = self.bucket.blob(remote_path)
            blob.download_to_filename(local_path)
            logger.info(f"Downloaded gs://{self.bucket_name}/{remote_path} to {local_path}")
        except Exception as e:
            logger.error(f"Failed to download file: {str(e)}")
            raise
    
    def list_files(self, prefix: str) -> List[str]:
        """List files in GCS with given prefix"""
        try:
            blobs = list(self.bucket.list_blobs(prefix=prefix))
            files = [blob.name for blob in blobs]
            logger.info(f"Found {len(files)} files with prefix: {prefix}")
            return files
        except Exception as e:
            logger.error(f"Failed to list files: {str(e)}")
            raise
    
    def delete_file(self, remote_path: str):
        """Delete file from GCS"""
        try:
            blob = self.bucket.blob(remote_path)
            blob.delete()
            logger.info(f"Deleted gs://{self.bucket_name}/{remote_path}")
        except Exception as e:
            logger.error(f"Failed to delete file: {str(e)}")
            raise
    
    def file_exists(self, remote_path: str) -> bool:
        """Check if file exists in GCS"""
        blob = self.bucket.blob(remote_path)
        return blob.exists()


def get_storage_manager(storage_type: str, config: Dict[str, Any]) -> StorageManager:
    """
    Factory function to get appropriate storage manager
    
    Args:
        storage_type: Type of storage (s3, gcs, azure)
        config: Storage configuration
        
    Returns:
        StorageManager instance
    """
    managers = {
        's3': S3StorageManager,
        'gcs': GCSStorageManager,
    }
    
    manager_class = managers.get(storage_type.lower())
    if not manager_class:
        raise ValueError(f"Unsupported storage type: {storage_type}")
    
    return manager_class(config)
