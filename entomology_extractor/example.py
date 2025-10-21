#!/usr/bin/env python3
"""
Example usage script for the Entomological Data Extractor
Demonstrates how to use the system programmatically
"""

from pathlib import Path
from gemini_client import GeminiEntomologyExtractor
from csv_handler import CSVOutputHandler

def example_usage():
    """Example of how to use the extractor programmatically"""
    
    # Setup paths
    base_dir = Path(__file__).parent
    input_dir = base_dir / "input"
    output_dir = base_dir / "output"
    
    print("🐝 Entomological Data Extractor - Example Usage")
    print("=" * 50)
    
    try:
        # Initialize the extractor
        print("1. Initializing Gemini client...")
        extractor = GeminiEntomologyExtractor()
        
        # Initialize CSV handler
        print("2. Initializing CSV handler...")
        csv_handler = CSVOutputHandler(output_dir)
        
        # Check for PDF files
        pdf_files = list(input_dir.glob("*.pdf"))
        if not pdf_files:
            print("❌ No PDF files found in input directory")
            print("Please add some PDF files to the input/ directory first")
            return
        
        print(f"3. Found {len(pdf_files)} PDF file(s)")
        
        # Process each PDF
        all_data = []
        for pdf_file in pdf_files:
            print(f"\n4. Processing: {pdf_file.name}")
            
            # Extract data
            extracted_data = extractor.extract_data_from_pdf(pdf_file)
            
            if extracted_data:
                print(f"   ✅ Extracted {len(extracted_data)} records")
                all_data.extend(extracted_data)
                
                # Save individual CSV
                csv_path = csv_handler.save_to_csv(extracted_data)
                print(f"   💾 Saved to: {csv_path}")
            else:
                print(f"   ⚠️  No data extracted")
        
        # Create combined CSV if multiple files
        if len(pdf_files) > 1 and all_data:
            print(f"\n5. Creating combined CSV with {len(all_data)} total records")
            pdf_names = [f.name for f in pdf_files]
            combined_csv = csv_handler.save_combined_csv(all_data, pdf_names)
            print(f"   💾 Combined CSV saved to: {combined_csv}")
        
        # Print summary
        print(f"\n6. Summary Report")
        print("-" * 30)
        summary = csv_handler.create_summary_report(all_data, [f.name for f in pdf_files])
        print(summary)
        
        print("\n🎉 Example completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("Make sure you have:")
        print("1. Set up your GEMINI_API_KEY in config/.env")
        print("2. Added PDF files to the input/ directory")
        print("3. Installed all dependencies: pip install -r requirements.txt")

if __name__ == "__main__":
    example_usage()

