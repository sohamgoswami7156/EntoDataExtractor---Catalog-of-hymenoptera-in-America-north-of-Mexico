#!/usr/bin/env python3
"""
Test script to extract data from the sample text file
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from gemini_client import GeminiEntomologyExtractor
from csv_handler import CSVOutputHandler

# Explicitly load environment variables
load_dotenv(Path(__file__).parent / "config" / ".env")

def test_text_extraction():
    """Test extraction with the sample text file"""
    
    print("🐝 Testing Entomological Data Extraction with Sample Text")
    print("=" * 60)
    
    # Setup paths
    base_dir = Path(__file__).parent
    input_file = base_dir / "input" / "sample_entomology_data.txt"
    output_dir = base_dir / "output"
    
    try:
        # Initialize components
        print("1. Initializing Gemini client...")
        extractor = GeminiEntomologyExtractor()
        
        print("2. Initializing CSV handler...")
        csv_handler = CSVOutputHandler(output_dir)
        
        # Check if sample file exists
        if not input_file.exists():
            print(f"❌ Sample file not found: {input_file}")
            return
        
        print(f"3. Processing sample file: {input_file.name}")
        print("-" * 40)
        
        # Extract data using the new text file method
        extracted_data = extractor.extract_data_from_file(input_file)
        
        if not extracted_data:
            print("⚠️  No data extracted from sample file")
            return
        
        print(f"✅ Successfully extracted {len(extracted_data)} records")
        
        # Save to CSV
        csv_path = csv_handler.save_to_csv(extracted_data, "sample_extraction_results.csv")
        
        print(f"💾 Results saved to: {csv_path}")
        
        # Show summary
        print("\n📊 EXTRACTION SUMMARY")
        print("=" * 30)
        summary = csv_handler.create_summary_report(extracted_data, [input_file.name])
        print(summary)
        
        # Show first few records
        print("\n🔍 SAMPLE RECORDS:")
        print("-" * 20)
        for i, record in enumerate(extracted_data[:5]):  # Show first 5 records
            print(f"\nRecord {i+1}:")
            for key, value in record.items():
                if value and value != "—":
                    print(f"  {key}: {value}")
        
        if len(extracted_data) > 5:
            print(f"\n... and {len(extracted_data) - 5} more records")
        
        print(f"\n🎉 Test completed successfully!")
        print(f"📁 Check the CSV file for complete results: {csv_path}")
        
    except Exception as e:
        print(f"❌ Error during extraction: {str(e)}")
        print("\nMake sure you have:")
        print("1. Set up your GEMINI_API_KEY in config/.env")
        print("2. Installed all dependencies: pip install -r requirements.txt")

if __name__ == "__main__":
    test_text_extraction()
