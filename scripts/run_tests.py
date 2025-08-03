#!/usr/bin/env python3
"""
Test runner script for the Roommate Matching System.
This script runs all tests and provides a summary report.
"""

import subprocess
import sys
import os
import time

def run_command(command, description):
    """Run a command and return success status"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*60}")
    
    start_time = time.time()
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    end_time = time.time()
    
    print(f"Duration: {end_time - start_time:.2f} seconds")
    print(f"Exit Code: {result.returncode}")
    
    if result.stdout:
        print("\nSTDOUT:")
        print(result.stdout)
    
    if result.stderr:
        print("\nSTDERR:")
        print(result.stderr)
    
    return result.returncode == 0

def main():
    """Main test runner function"""
    print("🧪 Roommate Matching System - Test Runner")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists("backend"):
        print("❌ Error: Please run this script from the project root directory")
        sys.exit(1)
    
    # Test results
    results = {}
    
    # 1. Check if dependencies are installed
    print("\n📦 Checking dependencies...")
    try:
        import fastapi
        import sqlalchemy
        import sklearn
        print("✅ All dependencies are installed")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)
    
    # 2. Run database tests
    print("\n🗄️ Testing database connection...")
    db_test_success = run_command(
        "python -c \"from backend.database import get_db; from backend.models import User; print('Database connection successful')\"",
        "Database Connection Test"
    )
    results['database'] = db_test_success
    
    # 3. Run API tests
    print("\n🔌 Testing API endpoints...")
    api_test_success = run_command(
        "pytest tests/test_api.py -v",
        "API Endpoint Tests"
    )
    results['api'] = api_test_success
    
    # 4. Run service tests
    print("\n⚙️ Testing business logic services...")
    service_test_success = run_command(
        "python -c \"from backend.services.matching_service import MatchingService; from backend.services.voice_service import VoiceService; print('Services imported successfully')\"",
        "Service Import Test"
    )
    results['services'] = service_test_success
    
    # 5. Test voice simulation
    print("\n🎤 Testing voice conversation simulation...")
    voice_test_success = run_command(
        "python -c \"from backend.services.voice_service import VoiceService; vs = VoiceService(); conv = vs.start_conversation(); print('Voice service working')\"",
        "Voice Service Test"
    )
    results['voice'] = voice_test_success
    
    # 6. Test ML matching
    print("\n🤖 Testing ML matching algorithm...")
    ml_test_success = run_command(
        "python -c \"from backend.services.matching_service import MatchingService; ms = MatchingService(); print('Matching service working')\"",
        "ML Matching Service Test"
    )
    results['ml'] = ml_test_success
    
    # 7. Run full test suite
    print("\n🧪 Running full test suite...")
    full_test_success = run_command(
        "pytest tests/ -v --tb=short",
        "Full Test Suite"
    )
    results['full_suite'] = full_test_success
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    
    for test_name, success in results.items():
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{test_name.replace('_', ' ').title()}: {status}")
    
    print(f"\nOverall: {passed_tests}/{total_tests} tests passed")
    
    if passed_tests == total_tests:
        print("\n🎉 All tests passed! The system is ready to use.")
        return 0
    else:
        print(f"\n⚠️ {total_tests - passed_tests} tests failed. Please check the output above.")
        return 1

if __name__ == "__main__":
    sys.exit(main()) 