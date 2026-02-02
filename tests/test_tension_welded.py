"""
Unit tests for Tension Member Welded module.

Tests follow the Arrange-Act-Assert (AAA) pattern:
- Arrange: Set up test data and expected values
- Act: Run the module with the input file
- Assert: Compare actual results with expected values
"""
import pytest
from pathlib import Path
from osdag_helper import run_module


class TestTensionMemberWelded:
    """Test suite for Tension Member Welded module."""
    
    def test_tension_welded_test1_designation(self, input_files_dir):
        """
        Test TensionWeldedTest1: Verify member designation.
        This test specifically checks the designation field for tension member.
        """
        # Arrange: Prepare input file path and expected designation
        input_file = input_files_dir / "TensionWeldedTest1"
        # Expected designation - will need to be filled based on actual spreadsheet data
        expected_designation = "50 x 50 x 6"  # TODO: Update with actual expected value
        
        # Act: Run the Osdag module with the input file
        results = run_module(str(input_file))
        
        # Assert: Verify designation matches expected value
        assert results['designation'] == expected_designation, \
            f"Expected designation '{expected_designation}', got '{results['designation']}'"
    
    
    def test_tension_welded_test1_weld_properties(self, input_files_dir):
        """
        Test TensionWeldedTest1: Weld size, strength, and stress.
        """
        # Arrange: Prepare input file path and expected weld properties
        input_file = input_files_dir / "TensionWeldedTest1"
        # Expected values - will need to be filled based on actual spreadsheet data
        expected_weld_size = 3  # TODO: Update with actual expected value
        expected_weld_strength = 400.0  # TODO: Update with actual expected value
        expected_weld_stress = 150.0  # TODO: Update with actual expected value
        
        # Act: Run the Osdag module with the input file
        results = run_module(str(input_file))
        
        # Assert: Verify weld properties match expected values
        assert results['weld_size'] == expected_weld_size, \
            f"Expected weld size {expected_weld_size}, got {results['weld_size']}"
        assert abs(results['weld_strength'] - expected_weld_strength) < 0.1, \
            f"Expected weld strength ~{expected_weld_strength}, got {results['weld_strength']}"
        assert abs(results['weld_stress'] - expected_weld_stress) < 0.1, \
            f"Expected weld stress ~{expected_weld_stress}, got {results['weld_stress']}"
    
    
    def test_tension_welded_test1_plate_dimensions(self, input_files_dir):
        """
        Test TensionWeldedTest1: Plate thickness, height, and length.
        """
        # Arrange: Prepare input file path and expected plate dimensions
        input_file = input_files_dir / "TensionWeldedTest1"
        expected_plate_thickness = 8  # TODO: Update with actual expected value
        expected_plate_height = 50  # TODO: Update with actual expected value
        expected_plate_length = 100  # TODO: Update with actual expected value
        
        # Act: Run the Osdag module with the input file
        results = run_module(str(input_file))
        
        # Assert: Verify plate dimensions match expected values
        assert results['plate_thickness'] == expected_plate_thickness, \
            f"Expected plate thickness {expected_plate_thickness}, got {results['plate_thickness']}"
        assert results['plate_height'] == expected_plate_height, \
            f"Expected plate height {expected_plate_height}, got {results['plate_height']}"
        assert results['plate_length'] == expected_plate_length, \
            f"Expected plate length {expected_plate_length}, got {results['plate_length']}"
    
    
    @pytest.mark.xfail(reason="Expected to fail - placeholder for a known issue or incomplete feature")
    def test_tension_welded_test2_expected_failure(self, input_files_dir):
        """
        Test TensionWeldedTest2: This test is expected to fail.
        Demonstrates the use of pytest.mark.xfail for expected failures.
        """
        # Arrange: Prepare input file path and expected values
        input_file = input_files_dir / "TensionWeldedTest2"
        # Deliberately using incorrect expected values to demonstrate xfail
        expected_designation = "WRONG DESIGNATION"
        
        # Act: Run the Osdag module with the input file
        results = run_module(str(input_file))
        
        # Assert: This assertion is expected to fail
        assert results['designation'] == expected_designation, \
            f"Expected designation '{expected_designation}', got '{results['designation']}'"
