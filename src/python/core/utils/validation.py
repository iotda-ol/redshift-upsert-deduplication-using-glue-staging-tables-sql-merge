"""
Validation Utilities
Data validation helpers
"""

from typing import Any, List, Dict, Optional
import re
import logging

logger = logging.getLogger(__name__)


class DataValidator:
    """Data validation utilities"""
    
    @staticmethod
    def validate_not_null(value: Any, field_name: str):
        """
        Validate that a value is not null
        
        Args:
            value: Value to validate
            field_name: Name of the field
            
        Raises:
            ValueError: If value is None
        """
        if value is None:
            raise ValueError(f"{field_name} cannot be null")
    
    @staticmethod
    def validate_type(value: Any, expected_type: type, field_name: str):
        """
        Validate value type
        
        Args:
            value: Value to validate
            expected_type: Expected type
            field_name: Name of the field
            
        Raises:
            TypeError: If value is not of expected type
        """
        if not isinstance(value, expected_type):
            raise TypeError(
                f"{field_name} must be of type {expected_type.__name__}, "
                f"got {type(value).__name__}"
            )
    
    @staticmethod
    def validate_length(
        value: str,
        min_length: Optional[int] = None,
        max_length: Optional[int] = None,
        field_name: str = "field"
    ):
        """
        Validate string length
        
        Args:
            value: String to validate
            min_length: Minimum length
            max_length: Maximum length
            field_name: Name of the field
            
        Raises:
            ValueError: If length is invalid
        """
        length = len(value)
        
        if min_length and length < min_length:
            raise ValueError(f"{field_name} must be at least {min_length} characters")
        
        if max_length and length > max_length:
            raise ValueError(f"{field_name} must be at most {max_length} characters")
    
    @staticmethod
    def validate_pattern(value: str, pattern: str, field_name: str):
        """
        Validate string against regex pattern
        
        Args:
            value: String to validate
            pattern: Regex pattern
            field_name: Name of the field
            
        Raises:
            ValueError: If pattern doesn't match
        """
        if not re.match(pattern, value):
            raise ValueError(f"{field_name} does not match required pattern")
    
    @staticmethod
    def validate_in_list(value: Any, valid_values: List[Any], field_name: str):
        """
        Validate value is in list of valid values
        
        Args:
            value: Value to validate
            valid_values: List of valid values
            field_name: Name of the field
            
        Raises:
            ValueError: If value not in list
        """
        if value not in valid_values:
            raise ValueError(
                f"{field_name} must be one of {valid_values}, got {value}"
            )
    
    @staticmethod
    def validate_record(
        record: Dict[str, Any],
        schema: Dict[str, Dict[str, Any]]
    ) -> bool:
        """
        Validate a record against a schema
        
        Args:
            record: Record to validate
            schema: Schema definition
            
        Returns:
            True if valid, raises exception otherwise
            
        Example schema:
            {
                'id': {'required': True, 'type': int},
                'name': {'required': True, 'type': str, 'min_length': 1},
                'email': {'required': False, 'type': str, 'pattern': r'.*@.*'}
            }
        """
        for field_name, rules in schema.items():
            value = record.get(field_name)
            
            # Check required
            if rules.get('required', False):
                DataValidator.validate_not_null(value, field_name)
            
            if value is not None:
                # Check type
                if 'type' in rules:
                    DataValidator.validate_type(value, rules['type'], field_name)
                
                # Check length for strings
                if isinstance(value, str):
                    if 'min_length' in rules or 'max_length' in rules:
                        DataValidator.validate_length(
                            value,
                            rules.get('min_length'),
                            rules.get('max_length'),
                            field_name
                        )
                    
                    # Check pattern
                    if 'pattern' in rules:
                        DataValidator.validate_pattern(value, rules['pattern'], field_name)
                
                # Check valid values
                if 'valid_values' in rules:
                    DataValidator.validate_in_list(value, rules['valid_values'], field_name)
        
        return True
