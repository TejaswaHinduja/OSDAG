"""
Unit tests for Cleat Angle Connection module.

Tests follow the Arrange-Act-Assert (AAA) pattern:
- Arrange: Set up test data and expected values
- Act: Run the module with the input file
- Assert: Compare actual results with expected values
"""
import pytest
from pathlib import Path
from osdag_helper import run_module


class TestCleatAngleConnection:
    """Test suite for Cleat Angle Connection module."""
    
    def test_cleat_angle_test1_designation(self, input_files_dir):
        """
        Test CleatAngleTest1: Verify angle designation.
        This test specifically checks the designation field.
        """
        # Arrange: Prepare input file path and expected designation
        input_file = input_files_dir / "CleatAngleTest1"
        # Expected designation - will need to be filled based on actual spreadsheet data
        # For now, using placeholder
        expected_designation = "75 x 75 x 6"  # TODO: Update with actual expected value
        
        # Act: Run the Osdag module with the input file
        results = run_module(str(input_file))
        
        # Assert: Verify designation matches expected value
        assert results['designation'] == expected_designation, \
            f"Expected designation '{expected_designation}', got '{results['designation']}'"
    
    
    def test_cleat_angle_test1_bolt_configuration(self, input_files_dir):
        """
        Test CleatAngleTest1: Bolt rows and columns configuration.
        This test checks bolt arrangement for cleat angle connection.
        """
        # Arrange: Prepare input file path and expected bolt configuration
        input_file = input_files_dir / "CleatAngleTest1"
        # Expected values - will need to be filled based on actual spreadsheet data
        expected_bolt_rows = 2  # TODO: Update with actual expected value
        expected_bolt_columns = 1  # TODO: Update with actual expected value
        expected_bolt_diameter = 16  # TODO: Update with actual expected value
        expected_bolt_grade = 8.8  # TODO: Update with actual expected value
        
        # Act: Run the Osdag module with the input file
        results = run_module(str(input_file))
        
        # Assert: Verify bolt configuration matches expected values
        assert results['bolt_rows'] == expected_bolt_rows, \
            f"Expected {expected_bolt_rows} bolt rows, got {results['bolt_rows']}"
        assert results['bolt_columns'] == expected_bolt_columns, \
            f"Expected {expected_bolt_columns} bolt column(s), got {results['bolt_columns']}"
        assert results['bolt_diameter'] == expected_bolt_diameter, \
            f"Expected bolt diameter {expected_bolt_diameter}, got {results['bolt_diameter']}"
        assert results['bolt_grade'] == expected_bolt_grade, \
            f"Expected bolt grade {expected_bolt_grade}, got {results['bolt_grade']}"
    
    
    def test_cleat_angle_test2_designation(self, input_files_dir):
        """
        Test CleatAngleTest2: Verify angle designation.
        This is the second test checking designation field.
        """
        # Arrange: Prepare input file path and expected designation
        input_file = input_files_dir / "CleatAngleTest2"
        expected_designation = "90 x 90 x 8"  # TODO: Update with actual expected value
        
        # Act: Run the Osdag module with the input file
        results = run_module(str(input_file))
        
        # Assert: Verify designation matches expected value
        assert results['designation'] == expected_designation, \
            f"Expected designation '{expected_designation}', got '{results['designation']}'"
    
    
    def test_cleat_angle_test3_bolt_configuration(self, input_files_dir):
        """
        Test CleatAngleTest3: Bolt rows and columns configuration.
        This test checks another bolt arrangement pattern.
        """
        # Arrange: Prepare input file path and expected bolt configuration
        input_file = input_files_dir / "CleatAngleTest3"
        expected_bolt_rows = 3  # TODO: Update with actual expected value
        expected_bolt_columns = 2  # TODO: Update with actual expected value
        expected_bolt_diameter = 20  # TODO: Update with actual expected value
        
        # Act: Run the Osdag module with the input file
        results = run_module(str(input_file))
        
        # Assert: Verify bolt configuration matches expected values
        assert results['bolt_rows'] == expected_bolt_rows, \
            f"Expected {expected_bolt_rows} bolt rows, got {results['bolt_rows']}"
        assert results['bolt_columns'] == expected_bolt_columns, \
            f"Expected {expected_bolt_columns} bolt columns, got {results['bolt_columns']}"
        assert results['bolt_diameter'] == expected_bolt_diameter, \
            f"Expected bolt diameter {expected_bolt_diameter}, got {results['bolt_diameter']}"
