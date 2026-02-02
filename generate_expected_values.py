"""
Script to generate expected values by running Osdag modules with input files.
This helps populate the test cases with actual expected values.
"""
import sys
from pathlib import Path
import yaml

# Add Osdag to path
osdag_path = Path(__file__).parent.parent / "Osdag" / "src"
sys.path.insert(0, str(osdag_path))

from tests.osdag_helper import run_module


def generate_expected_values_for_file(input_file_path):
    """
    Run Osdag with an input file and print the results.
    
    Args:
        input_file_path: Path to the input .osi file
    """
    print(f"\n{'='*80}")
    print(f"Processing: {input_file_path.name}")
    print(f"{'='*80}")
    
    try:
        results = run_module(str(input_file_path))
        
        print("\nExtracted Values:")
        print("-" * 80)
        for key, value in results.items():
            if value is not None:
                print(f"{key:30s} = {value}")
        
        return results
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        return None


def main():
    """Main function to process all input files."""
    
    # Path to input files
    input_dir = Path(__file__).parent.parent / "winter2025-testing-task-input-files"
    
    if not input_dir.exists():
        print(f"ERROR: Input directory not found: {input_dir}")
        return
    
    # Get all input files
    input_files = sorted(input_dir.glob("*Test*"))
    
    # Filter by module if specified
    module_filter = None
    if len(sys.argv) > 1:
        module_filter = sys.argv[1].lower()
        print(f"Filtering for: {module_filter}")
    
    all_results = {}
    
    for input_file in input_files:
        # Apply filter if specified
        if module_filter:
            if module_filter not in input_file.name.lower():
                continue
        
        results = generate_expected_values_for_file(input_file)
        if results:
            all_results[input_file.name] = results
    
    # Print summary
    print("\n" + "="*80)
    print("SUMMARY - Copy these values into your test files")
    print("="*80)
    
    for filename, results in all_results.items():
        print(f"\n# {filename}")
        for key, value in results.items():
            if value is not None:
                if isinstance(value, float):
                    print(f"expected_{key} = {value:.2f}")
                elif isinstance(value, str):
                    print(f'expected_{key} = "{value}"')
                else:
                    print(f"expected_{key} = {value}")


if __name__ == "__main__":
    print("""
Expected Values Generator for Osdag Tests
==========================================

This script runs Osdag modules with input files and extracts the output values.
You can then use these values as expected values in your test cases.

Usage:
    python generate_expected_values.py              # Process all files
    python generate_expected_values.py finplate     # Process only FinPlate files
    python generate_expected_values.py cleat        # Process only CleatAngle files
    python generate_expected_values.py tension      # Process only TensionWelded files

""")
    
    main()
