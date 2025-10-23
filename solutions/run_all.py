#!/usr/bin/env python3
"""
Run All Solutions
=================

This script runs all the Python exercise solutions to verify they work correctly.
It provides a comprehensive test of all the exercises in the collection.

Usage:
    python run_all.py
"""

import os
import sys
import importlib.util
import traceback
from pathlib import Path

def run_solution_file(file_path):
    """Run a single solution file and return success status."""
    try:
        print(f"\n{'='*60}")
        print(f"Running: {file_path}")
        print('='*60)
        
        # Read and execute the file
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()
        
        # Create a new module
        spec = importlib.util.spec_from_file_location("solution", file_path)
        module = importlib.util.module_from_spec(spec)
        
        # Execute the module
        spec.loader.exec_module(module)
        
        print(f"✅ {file_path} - SUCCESS")
        return True
        
    except Exception as e:
        print(f"❌ {file_path} - FAILED")
        print(f"Error: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        return False

def find_solution_files():
    """Find all solution files in the solutions directory."""
    solution_files = []
    solutions_dir = Path("solutions")
    
    if not solutions_dir.exists():
        print("❌ Solutions directory not found!")
        return solution_files
    
    # Find all Python files in subdirectories
    for py_file in solutions_dir.rglob("*.py"):
        if py_file.name != "run_all.py":  # Exclude this file
            solution_files.append(py_file)
    
    return sorted(solution_files)

def main():
    """Main function to run all solutions."""
    print("🐍 Python Exercise Solutions Runner")
    print("="*60)
    
    # Find all solution files
    solution_files = find_solution_files()
    
    if not solution_files:
        print("❌ No solution files found!")
        return
    
    print(f"Found {len(solution_files)} solution files to run...")
    
    # Track results
    successful = 0
    failed = 0
    results = []
    
    # Run each solution file
    for file_path in solution_files:
        success = run_solution_file(file_path)
        results.append((file_path, success))
        
        if success:
            successful += 1
        else:
            failed += 1
    
    # Print summary
    print(f"\n{'='*60}")
    print("SUMMARY")
    print('='*60)
    print(f"Total files: {len(solution_files)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    
    if failed > 0:
        print(f"\n❌ Failed files:")
        for file_path, success in results:
            if not success:
                print(f"  - {file_path}")
    
    if successful == len(solution_files):
        print(f"\n🎉 All solutions ran successfully!")
    else:
        print(f"\n⚠️  Some solutions failed. Check the output above for details.")
    
    return failed == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)