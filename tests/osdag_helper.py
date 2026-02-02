"""
Helper module for running Osdag modules and extracting test results.
"""
import yaml
import sys
import os
from pathlib import Path


def load_input_file(file_path):
    """
    Load an Osdag input file (.osi format - YAML).
    
    Args:
        file_path: Path to the .osi input file
        
    Returns:
        Dictionary containing the input parameters
    """
    with open(file_path, 'r') as f:
        data = yaml.load(f, yaml.Loader)
    return data


def run_module(input_file_path):
    """
    Run an Osdag module with the given input file and return the results.
    
    Args:
        input_file_path: Path to the .osi input file
        
    Returns:
        Dictionary containing the output parameters
    """
    # Import Osdag modules
    from osdag.design_type.connection.fin_plate_connection import FinPlateConnection
    from osdag.design_type.connection.cleat_angle_connection import CleatAngleConnection
    from osdag.design_type.tension_member.tension_welded import Tension_welded
    
    # Load input data
    input_data = load_input_file(input_file_path)
    
    # Determine which module to use based on the 'Module' field
    module_name = input_data.get('Module')
    
    module_map = {
        'Fin Plate Connection': FinPlateConnection,
        'Cleat Angle Connection': CleatAngleConnection,
        'Tension Member Design - Welded to End Gusset': Tension_welded,
    }
    
    if module_name not in module_map:
        raise ValueError(f"Unknown module: {module_name}")
    
    # Get the appropriate module class
    module_class = module_map[module_name]
    
    # Set logger to None (no GUI logging needed for tests)
    module_class.set_osdaglogger(None)
    
    # Set input values from the file
    module_class.set_input_values(module_class, input_data)
    
    # Extract results based on module type
    results = extract_results(module_class, module_name)
    
    return results


def extract_results(module_instance, module_name):
    """
    Extract test results from the module instance.
    
    Args:
        module_instance: Instance of the Osdag module
        module_name: Name of the module
        
    Returns:
        Dictionary containing relevant output values
    """
    results = {}
    
    if module_name == 'Fin Plate Connection':
        # Extract Fin Plate specific results
        results['weld_size'] = getattr(module_instance.weld, 'size', None)
        results['shear_capacity'] = getattr(module_instance, 'load', None)
        results['bearing_capacity'] = getattr(module_instance.bolt, 'bolt_bearing_capacity', None)
        results['bolt_grade'] = getattr(module_instance.bolt, 'bolt_grade_provided', None)
        results['bolt_rows'] = getattr(module_instance.bolt, 'row', None)
        results['bolt_diameter'] = getattr(module_instance.bolt, 'bolt_diameter_provided', None)
        results['capacity'] = getattr(module_instance.bolt, 'bolt_capacity', None)
        results['bolt_columns'] = getattr(module_instance.bolt, 'col', None)
        results['plate_thickness'] = getattr(module_instance.plate, 'thickness_provided', None)
        results['plate_height'] = getattr(module_instance.plate, 'height', None)
        results['plate_length'] = getattr(module_instance.plate, 'length', None)
        results['weld_strength'] = getattr(module_instance.weld, 'strength', None)
        results['weld_stress'] = getattr(module_instance.weld, 'stress', None)
        results['moment_capacity'] = getattr(module_instance, 'moment_capacity', None)
        
    elif module_name == 'Cleat Angle Connection':
        # Extract Cleat Angle specific results
        results['designation'] = getattr(module_instance.angle, 'designation', None)
        results['bolt_grade'] = getattr(module_instance.bolt, 'bolt_grade_provided', None)
        results['bolt_rows'] = getattr(module_instance.bolt, 'row', None)
        results['bolt_diameter'] = getattr(module_instance.bolt, 'bolt_diameter_provided', None)
        results['capacity'] = getattr(module_instance.bolt, 'bolt_capacity', None)
        results['bolt_columns'] = getattr(module_instance.bolt, 'col', None)
        results['angle_thickness'] = getattr(module_instance.angle, 'thickness', None)
        results['shear_capacity'] = getattr(module_instance, 'load', None)
        
    elif module_name == 'Tension Member Design - Welded to End Gusset':
        # Extract Tension Welded specific results
        results['designation'] = getattr(module_instance.section_size_1, 'designation', None)
        results['weld_size'] = getattr(module_instance.weld, 'size', None)
        results['weld_strength'] = getattr(module_instance.weld, 'strength', None)
        results['weld_stress'] = getattr(module_instance.weld, 'stress', None)
        results['plate_thickness'] = getattr(module_instance.plate, 'thickness_provided', None)
        results['plate_height'] = getattr(module_instance.plate, 'height', None)
        results['plate_length'] = getattr(module_instance.plate, 'length', None)
        results['tension_capacity'] = getattr(module_instance.section_size_1, 'tension_yielding_capacity', None)
        
    return results


def convert_to_comparable_value(value):
    """
    Convert a value to a format suitable for comparison.
    Handles None, numeric strings, and numeric values.
    
    Args:
        value: The value to convert
        
    Returns:
        Converted value (float, int, or string)
    """
    if value is None:
        return None
    
    if isinstance(value, str):
        # Try to convert to number if it's numeric
        try:
            if '.' in value:
                return float(value)
            else:
                return int(value)
        except ValueError:
            return value
    
    return value
