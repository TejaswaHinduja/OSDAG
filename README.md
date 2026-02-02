# Osdag Unit Tests

This repository contains unit tests for the Osdag steel design software, specifically testing the following modules:
- **Fin Plate Connection**
- **Cleat Angle Connection**
- **Tension Member Welded Design**

## Prerequisites

- Python 3.7 or higher
- Git
- pytest
- PyYAML
- Access to the Osdag repository

## Setup Instructions

### 1. Clone the Osdag Repository

First, clone the main Osdag repository:

```bash
git clone https://github.com/osdag-admin/Osdag.git
```

### 2. Clone This Test Repository

Clone this test repository in the same parent directory as Osdag:

```bash
git clone <your-test-repository-url> osdag-tests
```

Your directory structure should look like this:
```
parent-folder/
├── Osdag/
│   └── src/
│       └── osdag/
└── osdag-tests/
    ├── tests/
    ├── test_data/
    └── README.md
```

### 3. Install Dependencies

Navigate to the Osdag directory and install its requirements:

```bash
cd Osdag
pip install -r requirements.txt
```

Then install pytest and other test dependencies:

```bash
pip install pytest pytest-html pyyaml
```

### 4. Set Up Test Data

Ensure you have the input test files in the correct location. The test suite expects input files to be in:
```
parent-folder/winter2025-testing-task-input-files/
```

## Running the Tests

### Run All Tests

From the `osdag-tests` directory, run:

```bash
pytest tests/
```

### Run Tests with Verbose Output

```bash
pytest tests/ -v
```

### Run Tests for a Specific Module

Run only Fin Plate tests:
```bash
pytest tests/test_fin_plate.py -v
```

Run only Cleat Angle tests:
```bash
pytest tests/test_cleat_angle.py -v
```

Run only Tension Welded tests:
```bash
pytest tests/test_tension_welded.py -v
```

### Run Tests with HTML Report

```bash
pytest tests/ --html=report.html --self-contained-html
```

## Test Structure

Each test follows the **Arrange-Act-Assert (AAA)** pattern:

1. **Arrange**: Set up test data and expected values
2. **Act**: Run the Osdag module with the input file
3. **Assert**: Compare actual results with expected values

Example:
```python
def test_fin_plate_test1_basic_outputs(self, input_files_dir):
    # Arrange: Prepare input file path and expected values
    input_file = input_files_dir / "FinPlateTest1"
    expected_weld_size = 5
    
    # Act: Run the Osdag module with the input file
    results = run_module(str(input_file))
    
    # Assert: Verify outputs match expected values
    assert results['weld_size'] == expected_weld_size
```

## Test Coverage

The test suite includes **10+ test cases** covering:

### Fin Plate Connection (4 tests)
- `test_fin_plate_test1_basic_outputs`: Weld size, shear capacity, bearing capacity, bolt grade
- `test_fin_plate_test1_bolt_configuration`: **Bolt rows and columns** (requirement)
- `test_fin_plate_test1_plate_dimensions`: Plate dimensions and weld properties
- `test_fin_plate_test2_basic_outputs`: Additional fin plate test case
- `test_fin_plate_test3_bolt_configuration`: **Bolt rows and columns** (requirement)
- `test_fin_plate_test4_bolt_configuration`: Three-row bolt configuration

### Cleat Angle Connection (3 tests)
- `test_cleat_angle_test1_designation`: **Designation check** (requirement)
- `test_cleat_angle_test1_bolt_configuration`: Bolt arrangement
- `test_cleat_angle_test2_designation`: **Designation check** (requirement)
- `test_cleat_angle_test3_bolt_configuration`: Alternative bolt configuration

### Tension Member Welded (4 tests)
- `test_tension_welded_test1_designation`: Member designation
- `test_tension_welded_test1_weld_properties`: Weld size, strength, stress
- `test_tension_welded_test1_plate_dimensions`: Plate dimensions
- `test_tension_welded_test2_expected_failure`: Expected failure test (marked with `@pytest.mark.xfail`)

## Expected Failures

Tests that are expected to fail are marked with `@pytest.mark.xfail`. These tests will:
- Show as "xfailed" (expected failure) when they fail
- Show as "xpassed" (unexpected pass) if they pass
- Still allow the entire test suite to pass in pytest

## Project Files

- `tests/conftest.py`: Pytest configuration and fixtures
- `tests/osdag_helper.py`: Helper functions for loading input files and running Osdag modules
- `tests/test_fin_plate.py`: Fin Plate Connection test cases
- `tests/test_cleat_angle.py`: Cleat Angle Connection test cases
- `tests/test_tension_welded.py`: Tension Member Welded test cases

## Troubleshooting

### Import Errors

If you encounter import errors for Osdag modules, ensure:
1. The Osdag repository is cloned in the correct location
2. The Osdag dependencies are installed
3. The Python path is correctly configured in `conftest.py`

### Missing Input Files

If tests fail with file not found errors:
1. Verify the input files are in the `winter2025-testing-task-input-files/` directory
2. Check the file naming matches exactly (e.g., "FinPlateTest1", not "FinPlateTest1.osi")

### Test Failures

If tests fail unexpectedly:
1. Check that the expected values in the test files match the spreadsheet
2. Verify the Osdag version matches the one used to generate expected values
3. Review the test output for specific assertion failures

## Contributing

When adding new tests:
1. Follow the Arrange-Act-Assert pattern
2. Add comments clearly marking each section
3. Use descriptive test names
4. Update this README with new test descriptions
5. Make regular git commits with clear messages

## License

This test suite is provided for educational and testing purposes as part of the Osdag project.
