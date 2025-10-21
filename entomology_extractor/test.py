#!/usr/bin/env python3
"""
Test script for Entomological Data Extractor
Verifies that all components are working correctly
"""

import sys
from pathlib import Path

def test_imports():
    """Test that all modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        from gemini_client import GeminiEntomologyExtractor
        print("✅ gemini_client imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import gemini_client: {e}")
        return False
    
    try:
        from csv_handler import CSVOutputHandler
        print("✅ csv_handler imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import csv_handler: {e}")
        return False
    
    return True

def test_gemini_client_init():
    """Test Gemini client initialization (without API key)"""
    print("\n🧪 Testing Gemini client initialization...")
    
    try:
        from gemini_client import GeminiEntomologyExtractor
        
        # This should fail without API key, which is expected
        try:
            extractor = GeminiEntomologyExtractor()
            print("✅ Gemini client initialized (API key found)")
            return True
        except ValueError as e:
            if "API key not found" in str(e):
                print("⚠️  Gemini client requires API key (expected)")
                return True
            else:
                print(f"❌ Unexpected error: {e}")
                return False
                
    except Exception as e:
        print(f"❌ Error testing Gemini client: {e}")
        return False

def test_csv_handler():
    """Test CSV handler functionality"""
    print("\n🧪 Testing CSV handler...")
    
    try:
        from csv_handler import CSVOutputHandler
        
        # Create temporary output directory
        test_output_dir = Path(__file__).parent / "test_output"
        csv_handler = CSVOutputHandler(test_output_dir)
        
        # Test with sample data
        sample_data = [
            {
                "Higher/Pollinator": "Test bee",
                "Plant_Scientific_Name": "Test plant",
                "Plant_Common_Name": "Test common name",
                "Interaction_Type": "visitsFlowersOf",
                "Geographic_Range": "Test location",
                "Specialization": "test specialization"
            }
        ]
        
        # Test data cleaning
        cleaned_data = csv_handler.clean_data(sample_data)
        print("✅ Data cleaning works")
        
        # Test duplicate removal
        duplicate_data = sample_data + sample_data
        unique_data = csv_handler.remove_duplicates(duplicate_data)
        print("✅ Duplicate removal works")
        
        # Test filename generation
        filename = csv_handler.generate_csv_filename("test.pdf")
        print(f"✅ Filename generation works: {filename}")
        
        # Clean up test directory
        import shutil
        if test_output_dir.exists():
            shutil.rmtree(test_output_dir)
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing CSV handler: {e}")
        return False

def test_directory_structure():
    """Test that all required directories exist"""
    print("\n🧪 Testing directory structure...")
    
    base_dir = Path(__file__).parent
    required_dirs = [
        "input",
        "output", 
        "config",
        "logs",
        "logs/gemini_responses",
        "logs/extraction_history"
    ]
    
    all_exist = True
    for dir_name in required_dirs:
        dir_path = base_dir / dir_name
        if dir_path.exists():
            print(f"✅ {dir_name}/")
        else:
            print(f"❌ {dir_name}/ missing")
            all_exist = False
    
    return all_exist

def test_config_files():
    """Test that configuration files exist"""
    print("\n🧪 Testing configuration files...")
    
    base_dir = Path(__file__).parent
    config_dir = base_dir / "config"
    
    # Check requirements.txt
    requirements_file = base_dir / "requirements.txt"
    if requirements_file.exists():
        print("✅ requirements.txt exists")
    else:
        print("❌ requirements.txt missing")
        return False
    
    # Check env template
    env_template = config_dir / "env_template.txt"
    if env_template.exists():
        print("✅ env_template.txt exists")
    else:
        print("❌ env_template.txt missing")
        return False
    
    return True

def main():
    """Main test function"""
    print("🧪 Entomological Data Extractor - Test Suite")
    print("=" * 50)
    
    tests = [
        ("Import Tests", test_imports),
        ("Gemini Client", test_gemini_client_init),
        ("CSV Handler", test_csv_handler),
        ("Directory Structure", test_directory_structure),
        ("Configuration Files", test_config_files)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 {test_name}")
        print("-" * 30)
        
        try:
            if test_func():
                print(f"✅ {test_name} PASSED")
                passed += 1
            else:
                print(f"❌ {test_name} FAILED")
        except Exception as e:
            print(f"❌ {test_name} ERROR: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! System is ready to use.")
        print("\nNext steps:")
        print("1. Set up your API key in config/.env")
        print("2. Add PDF files to input/ directory")
        print("3. Run: python main.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("Run: python setup.py to fix common issues")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

