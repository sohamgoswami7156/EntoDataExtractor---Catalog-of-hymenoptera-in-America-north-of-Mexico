#!/usr/bin/env python3
"""
Main Entomological Data Extractor Script
Orchestrates the complete workflow from PDF input to CSV output
"""

import sys
import argparse
import logging
from pathlib import Path
from typing import List, Dict, Any

# Import our custom modules
from gemini_client import GeminiEntomologyExtractor
from csv_handler import CSVOutputHandler

def setup_argument_parser() -> argparse.ArgumentParser:
    """Setup command line argument parser"""
    parser = argparse.ArgumentParser(
        description="Extract entomological data from PDFs using Gemini API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                                    # Process all PDFs in input/ directory
  python main.py --input bee_data.pdf              # Process specific PDF file
  python main.py --output custom_output.csv        # Specify custom output filename
  python main.py --api-key YOUR_API_KEY            # Use specific API key
  python main.py --verbose                         # Enable verbose logging
        """
    )
    
    parser.add_argument(
        '--input', '-i',
        type=str,
        help='Specific PDF file to process (if not provided, processes all PDFs in input/ directory)'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        help='Custom output CSV filename (optional)'
    )
    
    parser.add_argument(
        '--api-key', '-k',
        type=str,
        help='Gemini API key (if not provided, loads from .env file)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose logging'
    )
    
    parser.add_argument(
        '--input-dir',
        type=str,
        default='input',
        help='Input directory containing PDF files (default: input)'
    )
    
    parser.add_argument(
        '--output-dir',
        type=str,
        default='output',
        help='Output directory for CSV files (default: output)'
    )
    
    parser.add_argument(
        '--combine',
        action='store_true',
        help='Combine all extracted data into a single CSV file'
    )
    
    return parser

def validate_environment() -> bool:
    """Validate that the environment is properly set up"""
    base_dir = Path(__file__).parent
    
    # Check if input directory exists
    input_dir = base_dir / "input"
    if not input_dir.exists():
        print(f"❌ Input directory not found: {input_dir}")
        print("Please create the input directory and add your PDF files.")
        return False
    
    # Check if there are PDF files
    pdf_files = list(input_dir.glob("*.pdf"))
    if not pdf_files:
        print(f"❌ No PDF files found in {input_dir}")
        print("Please add PDF files to the input directory.")
        return False
    
    print(f"✅ Found {len(pdf_files)} PDF file(s) in input directory")
    return True

def process_single_pdf(pdf_path: Path, extractor: GeminiEntomologyExtractor, 
                      csv_handler: CSVOutputHandler, output_filename: str = None) -> Path:
    """
    Process a single PDF file
    
    Args:
        pdf_path: Path to the PDF file
        extractor: Gemini extractor instance
        csv_handler: CSV output handler
        output_filename: Custom output filename
        
    Returns:
        Path to the generated CSV file
    """
    print(f"\n📄 Processing: {pdf_path.name}")
    print("=" * 50)
    
    try:
        # Extract data using Gemini
        extracted_data = extractor.extract_data_from_pdf(pdf_path)
        
        if not extracted_data:
            print(f"⚠️  No data extracted from {pdf_path.name}")
            return None
        
        # Generate output filename
        if not output_filename:
            output_filename = csv_handler.generate_csv_filename(pdf_path.name)
        
        # Save to CSV
        csv_path = csv_handler.save_to_csv(extracted_data, output_filename)
        
        print(f"✅ Successfully processed {pdf_path.name}")
        print(f"📊 Extracted {len(extracted_data)} records")
        print(f"💾 Saved to: {csv_path}")
        
        return csv_path
        
    except Exception as e:
        print(f"❌ Error processing {pdf_path.name}: {str(e)}")
        return None

def process_multiple_pdfs(input_dir: Path, extractor: GeminiEntomologyExtractor,
                         csv_handler: CSVOutputHandler, combine: bool = False) -> List[Path]:
    """
    Process multiple PDF files
    
    Args:
        input_dir: Directory containing PDF files
        extractor: Gemini extractor instance
        csv_handler: CSV output handler
        combine: Whether to combine all data into a single CSV
        
    Returns:
        List of paths to generated CSV files
    """
    pdf_files = list(input_dir.glob("*.pdf"))
    generated_csvs = []
    all_extracted_data = []
    processed_pdf_names = []
    
    print(f"\n🔄 Processing {len(pdf_files)} PDF file(s)")
    print("=" * 50)
    
    for pdf_file in pdf_files:
        try:
            # Extract data
            extracted_data = extractor.extract_data_from_pdf(pdf_file)
            
            if extracted_data:
                all_extracted_data.extend(extracted_data)
                processed_pdf_names.append(pdf_file.name)
                
                # Save individual CSV if not combining
                if not combine:
                    csv_path = csv_handler.save_to_csv(extracted_data)
                    generated_csvs.append(csv_path)
                    print(f"✅ {pdf_file.name}: {len(extracted_data)} records")
                else:
                    print(f"✅ {pdf_file.name}: {len(extracted_data)} records (will be combined)")
            else:
                print(f"⚠️  {pdf_file.name}: No data extracted")
                
        except Exception as e:
            print(f"❌ Error processing {pdf_file.name}: {str(e)}")
            continue
    
    # Create combined CSV if requested
    if combine and all_extracted_data:
        print(f"\n🔄 Creating combined CSV with {len(all_extracted_data)} total records")
        combined_csv = csv_handler.save_combined_csv(all_extracted_data, processed_pdf_names)
        generated_csvs.append(combined_csv)
        print(f"💾 Combined CSV saved to: {combined_csv}")
    
    return generated_csvs

def print_summary(csv_handler: CSVOutputHandler, all_data: List[Dict[str, Any]], 
                 pdf_names: List[str]):
    """Print extraction summary"""
    if not all_data:
        print("\n📊 SUMMARY: No data was extracted")
        return
    
    summary = csv_handler.create_summary_report(all_data, pdf_names)
    print(summary)

def main():
    """Main function"""
    # Parse command line arguments
    parser = setup_argument_parser()
    args = parser.parse_args()
    
    # Setup logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    print("🐝 Entomological Data Extractor")
    print("=" * 40)
    
    # Get base directory
    base_dir = Path(__file__).parent
    
    # Setup paths
    input_dir = base_dir / args.input_dir
    output_dir = base_dir / args.output_dir
    
    # Validate environment
    if not validate_environment():
        sys.exit(1)
    
    try:
        # Initialize components
        print("\n🔧 Initializing components...")
        extractor = GeminiEntomologyExtractor(api_key=args.api_key)
        csv_handler = CSVOutputHandler(output_dir)
        print("✅ Components initialized successfully")
        
        # Process files
        if args.input:
            # Process single file
            pdf_path = Path(args.input)
            if not pdf_path.exists():
                print(f"❌ File not found: {pdf_path}")
                sys.exit(1)
            
            csv_path = process_single_pdf(pdf_path, extractor, csv_handler, args.output)
            if csv_path:
                print(f"\n🎉 Extraction completed successfully!")
                print(f"📁 Output file: {csv_path}")
            else:
                print(f"\n❌ Extraction failed")
                sys.exit(1)
                
        else:
            # Process all PDFs in input directory
            generated_csvs = process_multiple_pdfs(input_dir, extractor, csv_handler, args.combine)
            
            if generated_csvs:
                print(f"\n🎉 Extraction completed successfully!")
                print(f"📁 Generated {len(generated_csvs)} CSV file(s):")
                for csv_path in generated_csvs:
                    print(f"   - {csv_path}")
            else:
                print(f"\n❌ No CSV files were generated")
                sys.exit(1)
        
        print(f"\n📋 Logs saved to: {base_dir / 'logs'}")
        print("✨ Thank you for using the Entomological Data Extractor!")
        
    except KeyboardInterrupt:
        print(f"\n\n⚠️  Process interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

