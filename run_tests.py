"""
Test Runner for Avatar AI
Comprehensive test execution with reporting
"""

import subprocess
import sys
import os
from pathlib import Path
from datetime import datetime

# Project root
project_root = Path(__file__).parent

def run_tests(test_type="all", verbose=False, coverage=True):
    """
    Run tests with specified configuration
    
    Args:
        test_type: "all", "unit", "integration", "performance"
        verbose: Enable verbose output
        coverage: Generate coverage report
    """
    
    print("="*70)
    print(f"AVATAR AI TEST SUITE - {test_type.upper()}")
    print("="*70)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Build pytest command
    cmd = [sys.executable, "-m", "pytest"]
    
    # Add test type filter
    if test_type == "unit":
        cmd.extend(["-m", "unit"])
    elif test_type == "integration":
        cmd.extend(["-m", "integration"])
    elif test_type == "performance":
        cmd.extend(["-m", "performance", "-v"])
    
    # Add options
    if verbose:
        cmd.append("-vv")
    else:
        cmd.append("-v")
    
    if coverage:
        cmd.extend([
            "--cov=backend",
            "--cov-report=html",
            "--cov-report=term-missing"
        ])
    
    # Add output file
    test_dir = project_root / "tests"
    cmd.append(str(test_dir))
    
    # Run pytest
    print(f"Command: {' '.join(cmd)}\n")
    
    result = subprocess.run(cmd, cwd=project_root)
    
    # Print summary
    print("\n" + "="*70)
    if result.returncode == 0:
        print("TEST SUMMARY: ALL TESTS PASSED")
    else:
        print(f"TEST SUMMARY: TESTS FAILED (exit code: {result.returncode})")
    print("="*70)
    
    if coverage:
        print("\nCoverage report generated in htmlcov/index.html")
    
    return result.returncode


def run_quick_test():
    """Run quick unit tests only"""
    print("Running quick test suite (unit tests only)...\n")
    return run_tests(test_type="unit", verbose=False, coverage=False)


def run_full_test():
    """Run all tests with coverage"""
    print("Running full test suite...\n")
    return run_tests(test_type="all", verbose=True, coverage=True)


def run_performance_test():
    """Run performance tests"""
    print("Running performance tests...\n")
    return run_tests(test_type="performance", verbose=True, coverage=False)


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Run Avatar AI test suite"
    )
    parser.add_argument(
        "--type",
        choices=["all", "unit", "integration", "performance"],
        default="all",
        help="Type of tests to run"
    )
    parser.add_argument(
        "--coverage",
        action="store_true",
        help="Generate coverage report"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Verbose output"
    )
    parser.add_argument(
        "--quick",
        action="store_true",
        help="Run quick tests only (unit tests)"
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Run full test suite with coverage"
    )
    
    args = parser.parse_args()
    
    if args.quick:
        exit_code = run_quick_test()
    elif args.full:
        exit_code = run_full_test()
    else:
        exit_code = run_tests(
            test_type=args.type,
            verbose=args.verbose,
            coverage=args.coverage or args.type == "all"
        )
    
    sys.exit(exit_code)
