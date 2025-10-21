# Entomological Data Extractor

A Python-based system that uses Google Gemini API to extract structured entomological data from PDF documents and convert them to CSV format.

## Features

- **Direct PDF Processing**: Uploads PDFs directly to Gemini API (no local OCR required)
- **Structured Data Extraction**: Extracts pollinator-plant interactions with standardized fields
- **CSV Output**: Generates clean, structured CSV files with proper formatting
- **Batch Processing**: Process multiple PDFs at once
- **Comprehensive Logging**: Tracks all API responses and extraction history
- **Duplicate Removal**: Automatically removes duplicate records
- **Flexible Output**: Individual or combined CSV generation

## Quick Start

1. **Install dependencies**:
   ```bash
   pip install -r entomology_extractor/requirements.txt
   ```

2. **Setup API key**:
   ```bash
   cd entomology_extractor
   python setup.py
   # Edit config/.env with your Gemini API key
   ```

3. **Add PDF files** to `entomology_extractor/input/` directory

4. **Run extraction**:
   ```bash
   python main.py
   ```

## Usage Examples

```bash
# Process all PDFs in input directory
python main.py

# Process specific PDF
python main.py --input bee_data.pdf

# Combine all data into one CSV
python main.py --combine

# Verbose logging
python main.py --verbose
```

## Output Format

The system generates CSV files with these columns:
- **Higher/Pollinator**: Genus + species of pollinator
- **Plant_Scientific_Name**: Latin name of associated plant
- **Plant_Common_Name**: Common name of plant
- **Interaction_Type**: visitsFlowersOf or collectsPollenOf
- **Geographic_Range**: Geographic distribution
- **Specialization**: Ecological specialization terms

## Requirements

- Python 3.7+
- Google Gemini API key
- Dependencies listed in `requirements.txt`

## Documentation

See `entomology_extractor/README.md` for complete documentation.
