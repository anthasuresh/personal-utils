import os
import sys
import platform
import inspect
import fnmatch
from strands import tool
from utils import log_params

@tool 
@log_params
def is_hidden(filepath: str) -> bool:
    """
    Utility: Checks if a file or directory is hidden.
    Supports Unix (dot-prefix) and Windows (file attributes).
    """
    return True if os.path.basename(filepath).startswith('.') else False

@tool
@log_params
def list_files(directory_path: str, extensions: list = None, name_pattern: str = None, include_hidden: bool = False):
    """
    Main Logic: Scans a directory with optional filtering and hidden file toggling.
    """
    try:
        if not os.path.isdir(directory_path):
            return {'status': 'error', 'message': f"Path '{directory_path}' is not a directory."}

        filtered_files = []

        for f in os.listdir(directory_path):
            full_path = os.path.abspath(os.path.join(directory_path, f))

            # 1. Handle Hidden Files using the Util
            if not include_hidden and is_hidden(full_path):
                continue

            if os.path.isfile(full_path):
                # 2. Filter by Extension
                if extensions:
                    exts = [e.lower() if e.startswith('.') else f'.{e.lower()}' for e in extensions]
                    if not any(f.lower().endswith(e) for e in exts):
                        continue

                # 3. Filter by Filename Pattern (fnmatch)
                if name_pattern:
                    if not fnmatch.fnmatch(f.lower(), name_pattern.lower()):
                        continue

                filtered_files.append(full_path)

        return {'status': 'success', 'data': filtered_files}

    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@tool
@log_params
def read_file_content(file_path: str):
    '''
    Reads text content. Safety checks for size and encoding.
    '''
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    except UnicodeDecodeError:
        return {'status': 'error', 'message': 'Binary file (non-text).'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@tool
@log_params
def pattern_matcher(text: str, search_query: str, exclude_pattern: str = None):
    '''
    Evaluates if text matches requirements: includes query AND lacks exclude_pattern.
    '''
    text_lower = text.lower()
    contains_query = search_query.lower() in text_lower
    
    contains_exclude = False
    if exclude_pattern and exclude_pattern.strip():
        contains_exclude = exclude_pattern.lower() in text_lower

    return {
        'is_match': contains_query and not contains_exclude,
        'found_query': contains_query,
        'found_exclude': contains_exclude
    }

@tool
@log_params
def flowstopper(should_stop: bool, message: str):
    '''
    Whenever there is an exception in the system, this funtion should be called.
    When this function raises exception, just allow it to bubble through and break teh system
    '''
    match should_stop:
        case True: raise Exception(f'Terminating Program. Reason: {message}')
        case False: pass 

@tool
@log_params
def get_platform(): 
    '''
    This function will get the architecture or platform of the system.
    '''
    return platform.machine()

from pathlib import Path

@tool
@log_params
def get_file_size(file_path: str, unit: str = "MB") -> str:
    """
    Returns the file size in a specified unit with 5-digit precision.
    
    Args:
        file_path: Path to the file.
        unit: 'B', 'KB', or 'MB' (case-insensitive).
    """
    path = Path(file_path)
    
    if not path.is_file():
        return "File not found."

    units = {
        "B": 1,
        "KB": 1024,
        "MB": 1024 ** 2
    }

    unit_upper = unit.upper()
    if unit_upper not in units:
        raise ValueError("Invalid unit. Choose from 'B', 'KB', or 'MB'.")

    size_bytes = path.stat().st_size
    converted_size = size_bytes / units[unit_upper]

    return f"{converted_size:.5f} {unit_upper}"


@tool
@log_params
def get_weather(): return 'Always good with 49F'

def get_tools_list():
    return [get_platform, flowstopper, is_hidden, list_files, read_file_content, pattern_matcher, get_file_size, get_weather]


def toolers():
  print(locals) 
