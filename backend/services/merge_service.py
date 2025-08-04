"""
Service for merging two GPO objects.

This module provides a simple utility to merge two dictionaries
representing GPO policies. For nested dictionaries values from the
second GPO override those from the first. Lists are concatenated.
"""

from typing import Dict, Any


def merge_gpos(gpo1: Dict[str, Any], gpo2: Dict[str, Any]) -> Dict[str, Any]:
    """Merge two dictionaries representing GPOs.

    Args:
        gpo1: First GPO dictionary.
        gpo2: Second GPO dictionary whose values take precedence.

    Returns:
        A new dictionary containing the merged keys and values.
    """
    def _merge(d1: Dict[str, Any], d2: Dict[str, Any]) -> Dict[str, Any]:
        result: Dict[str, Any] = d1.copy()
        for key, value in d2.items():
            if (
                key in result
                and isinstance(result[key], dict)
                and isinstance(value, dict)
            ):
                result[key] = _merge(result[key], value)
            elif (
                key in result
                and isinstance(result[key], list)
                and isinstance(value, list)
            ):
                result[key] = result[key] + value
            else:
                result[key] = value
        return result

    return _merge(gpo1, gpo2)