from pathlib import Path
from typing import List

from extractor.python_extractor import PythonExtractor
from extractor.c_extractor import CExtractor
from extractor.cpp_extractor import CppExtractor
from extractor.java_extractor import JavaExtractor
from extractor.javascript_extractor import JavaScriptExtractor
from extractor.typescript_extractor import TypeScriptExtractor

from utils.extractor_utils import collect_docstrings_in_project, collect_all_docstrings_in_project, save_docstrings_to_json
from utils.git_utils import clone_git_repo, cleanup_git_repo
from utils.logger import logger
from utils.datamodels import Docstring

# Dictionary mapping language names to extractors
EXTRACTORS = {
    'python': PythonExtractor(),
    'c': CExtractor(),
    'cpp': CppExtractor(),
    'java': JavaExtractor(),
    'javascript': JavaScriptExtractor(),
    'typescript': TypeScriptExtractor(),
}

def extract_docstrings(
    repo_url: str,
    repo_dir: str = './repo',
    clean_up: bool = True,
) -> List[Docstring] | None:
    """
    Extract docstrings from a local directory or a git repository.

    Args:
        repo_url (str): URL of the git repository to clone and extract docstrings from.
        repo_dir (str): Target directory for cloning the repository. Defaults to './repo'.
        clean_up (bool): Whether to remove the cloned repository after extraction. Defaults to True.

    Returns:
        List[Docstring] | None: List of extracted docstrings or None if extraction failed.
    """

    # Clone repo
    logger.info(f"Cloning repository from '{repo_url}' to '{repo_dir}'...")
    success, message = clone_git_repo(repo_url, repo_dir)

    if not success:
        logger.error(f"Failed to clone repository: {message}")
        return None

    input_path = Path(repo_dir)
    logger.info(f"Repository cloned successfully to '{input_path}'")

    # Validate input directory exists and is a directory
    if not input_path.exists() or not input_path.is_dir():
        logger.error(f"Input directory '{input_path}' does not exist or is not a directory.")
        return None

    # Extract docstrings using all supported extractors
    all_extractors = list(EXTRACTORS.values())
    logger.info(f"Extracting docstrings from {input_path} using all supported extractors...")
    results = collect_all_docstrings_in_project(input_path, all_extractors)

    if results is None:
        logger.error("Docstring extraction failed.")
        return None
    
    # Clean up cloned repo
    if clean_up:
        logger.info(f"Cleaning up cloned repository at '{input_path}'...")
        cleanup_success, cleanup_message = cleanup_git_repo(str(input_path))

        if cleanup_success:
            logger.info("Repository cleaned up successfully")
        else:
            logger.warning(f"Cleanup failed: {cleanup_message}")
        
    return results
