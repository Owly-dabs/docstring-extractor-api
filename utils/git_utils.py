import subprocess
import shutil
from pathlib import Path
from typing import Tuple

from utils.logger import logger


def clone_git_repo(
    repo_url: str,
    target_dir: str = "./repo",
    depth: int = 1
    ) -> Tuple[bool, str]:
    """
    Clone a remote git repository to a local target directory.

    Args:
        repo_url: The URL of the remote git repository to clone
        target_dir: The local directory path where the repository should be cloned
        depth: The number of commits to fetch (default: 1 for shallow clone with only latest commit)

    Returns:
        Tuple of (success: bool, message: str) indicating the operation result
    """
    try:
        # Convert to Path object for better path handling
        target_path = Path(target_dir).resolve()

        # Check if target directory already exists
        if target_path.exists():
            return False, f"Target directory '{target_dir}' already exists"

        # Create parent directories if they don't exist
        target_path.parent.mkdir(parents=True, exist_ok=True)

        # Build git clone command with depth parameter for shallow clone
        cmd = ['git', 'clone', '--depth', str(depth), repo_url, str(target_path)]

        # Clone the repository
        result = subprocess.run(
            cmd,
            check=True,
            capture_output=True,
            text=True
        )

        clone_type = "shallow clone" if depth == 1 else f"clone with depth {depth}"
        logger.info(f"Successfully created {clone_type} of '{repo_url}' to '{target_dir}'")
        return True, "success"

    except subprocess.CalledProcessError as e:
        error_msg = f"Failed to clone repository: {e.stderr.strip()}"
        logger.warning(error_msg)
        return False, error_msg
    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        logger.warning(error_msg)
        return False, error_msg


def cleanup_git_repo(repo_dir: str = "./repo") -> Tuple[bool, str]:
    """
    Remove a cloned git repository from the local directory.

    Args:
        repo_dir: The local directory path of the cloned repository to remove

    Returns:
        Tuple of (success: bool, message: str) indicating the operation result
    """
    try:
        repo_path = Path(repo_dir).resolve()

        if not repo_path.exists():
            return False, f"Repository directory '{repo_dir}' does not exist"

        if not repo_path.is_dir():
            return False, f"'{repo_dir}' is not a directory"

        # Remove the entire directory tree
        shutil.rmtree(repo_path)

        logger.info(f"Successfully removed repository from '{repo_dir}'")
        return True, "success"

    except Exception as e:
        error_msg = f"Failed to remove repository: {str(e)}"
        logger.warning(error_msg)
        return False, error_msg
