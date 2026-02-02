"""
Pytest configuration file for Osdag tests.
"""
import pytest
import sys
from pathlib import Path

# Add the Osdag source directory to the Python path
# Assuming Osdag is cloned in the parent directory
osdag_path = Path(__file__).parent.parent.parent / "Osdag" / "src"
if osdag_path.exists():
    sys.path.insert(0, str(osdag_path))
else:
    raise ImportError(f"Osdag repository not found at {osdag_path}. Please clone it first.")


@pytest.fixture(scope="session")
def test_data_dir():
    """
    Fixture providing the path to the test data directory.
    """
    return Path(__file__).parent.parent / "test_data"


@pytest.fixture(scope="session")
def input_files_dir():
    """
    Fixture providing the path to the input files directory.
    """
    # Assuming input files are in winter2025-testing-task-input-files folder
    return Path(__file__).parent.parent.parent / "winter2025-testing-task-input-files"
