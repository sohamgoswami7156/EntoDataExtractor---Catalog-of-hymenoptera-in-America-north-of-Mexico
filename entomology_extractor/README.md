# 🐝 Entomological Data Extractor

A Python-based system that uses Google Gemini API to extract structured entomological data from PDF documents and convert them to CSV format.

## 🎯 Overview

This tool processes multi-page entomological PDFs containing pollinator-plant interaction data and extracts structured information using Google's Gemini AI model. The system handles both text-based and scanned PDFs, with Gemini performing all text extraction and interpretation internally.

## 📋 Features

- **Direct PDF Processing**: Uploads PDFs directly to Gemini API (no local OCR required)
- **Structured Data Extraction**: Extracts pollinator-plant interactions with standardized fields
- **CSV Output**: Generates clean, structured CSV files with proper formatting
- **Batch Processing**: Process multiple PDFs at once
- **Comprehensive Logging**: Tracks all API responses and extraction history
- **Duplicate Removal**: Automatically removes duplicate records
- **Flexible Output**: Individual or combined CSV generation

## 📊 Output Format

The system generates CSV files with the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| Higher/Pollinator | Genus + species of pollinator | Colletes arizonensis |
| Plant_Scientific_Name | Latin name of associated plant | Cercidium torreyanum |
| Plant_Common_Name | Common name of plant | Blue palo verde |
| Interaction_Type | Type of interaction | visitsFlowersOf / collectsPollenOf |
| Geographic_Range | Geographic distribution | Arizona, USA |
| Specialization | Ecological specialization | oligolectic / polylectic |

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd entomology_extractor

# Install dependencies
pip install -r requirements.txt
```

### 2. Setup API Key

Create a `.env` file in the `config/` directory:

```bash
# Copy the template
cp config/env_template.txt config/.env

# Edit the file and add your Gemini API key
echo "GEMINI_API_KEY=your_actual_api_key_here" > config/.env
```

### 3. Add PDF Files

Place your entomological PDF files in the `input/` directory:

```bash
# Example
cp your_bee_data.pdf input/
```

### 4. Run Extraction

```bash
# Process all PDFs in input directory
python main.py

# Process a specific PDF
python main.py --input bee_data.pdf

# Combine all data into one CSV
python main.py --combine

# Verbose output
python main.py --verbose
```

## 📁 Project Structure

```
entomology_extractor/
├── input/                    # Place PDF files here
│   └── bee_data.pdf
├── output/                   # Generated CSV files
│   └── bee_data_extracted.csv
├── config/
│   ├── .env                  # API key configuration
│   └── env_template.txt      # Template for .env
├── logs/
│   ├── gemini_responses/     # Raw API responses
│   └── extraction_history/   # Processing logs
├── gemini_client.py          # Gemini API client
├── csv_handler.py           # CSV output handler
├── main.py                  # Main processing script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔧 Command Line Options

```bash
python main.py [OPTIONS]

Options:
  -i, --input FILE           Process specific PDF file
  -o, --output FILE          Custom output CSV filename
  -k, --api-key KEY          Gemini API key (overrides .env)
  -v, --verbose              Enable verbose logging
  --input-dir DIR            Input directory (default: input)
  --output-dir DIR           Output directory (default: output)
  --combine                  Combine all data into single CSV
  -h, --help                 Show help message
```

## 📝 Usage Examples

### Basic Usage
```bash
# Process all PDFs in input directory
python main.py
```

### Single File Processing
```bash
# Process specific PDF with custom output name
python main.py --input bee_species.pdf --output my_results.csv
```

### Batch Processing with Combination
```bash
# Process all PDFs and combine into one CSV
python main.py --combine
```

### Verbose Logging
```bash
# Enable detailed logging for debugging
python main.py --verbose
```

## 🔍 How It Works

### 1. PDF Upload
- PDFs are uploaded directly to Google Gemini API
- No local text extraction or OCR libraries required
- Gemini handles both text reading and interpretation

### 2. AI Processing
- Gemini analyzes the PDF content using advanced multimodal capabilities
- Extracts structured data according to predefined schema
- Handles both text-based and scanned PDFs

### 3. Data Extraction
The system looks for:
- Pollinator species names (genus + species)
- Associated plant species (scientific and common names)
- Interaction types (visitsFlowersOf, collectsPollenOf)
- Geographic range information
- Ecological specialization terms

### 4. Output Generation
- Converts extracted data to structured CSV format
- Removes duplicates and validates data
- Generates summary reports

## 📋 Example Input/Output

### Input PDF Excerpt:
```
Colletes arizonensis Stephen, 1954. Kans. Univ. Sci. Bul. 36: 204. ♂, ♀.
Pollen: Unknown, but visits flowers of Cercidium torreyanum.

Colletes gilensis Cockerell, 1897. Ann. and Mag. Nat. Hist. (6) 19: 41. ♂.
Pollen: Unknown, but visits flowers of Melilotus alba, Petalostemon candidus, Solidago canadensis.
```

### Output CSV:
```csv
Higher/Pollinator,Plant_Scientific_Name,Plant_Common_Name,Interaction_Type,Geographic_Range,Specialization
Colletes arizonensis,Cercidium torreyanum,—,visitsFlowersOf,Arizona USA,—
Colletes gilensis,Melilotus alba,white sweetclover,visitsFlowersOf,—,—
Colletes gilensis,Petalostemon candidus,—,visitsFlowersOf,—,—
Colletes gilensis,Solidago canadensis,Canada goldenrod,visitsFlowersOf,—,—
```

## 🔧 Configuration

### Environment Variables
- `GEMINI_API_KEY`: Your Google Gemini API key (required)

### Logging
- All API responses are logged to `logs/gemini_responses/`
- Processing history is logged to `logs/extraction_history/`
- Use `--verbose` flag for detailed debugging information

## 🛠️ Dependencies

- `google-generativeai`: Google Gemini API client
- `python-dotenv`: Environment variable management
- `pandas`: Data manipulation and CSV generation
- `pathlib`: Modern path handling

## ⚠️ Important Notes

1. **API Key**: You need a valid Google Gemini API key to use this tool
2. **File Limits**: Gemini has file size limits (check current API documentation)
3. **Rate Limits**: Be aware of API rate limits for large batch processing
4. **Data Quality**: Extraction quality depends on PDF content clarity and structure

## 🐛 Troubleshooting

### Common Issues

1. **API Key Error**
   ```
   ValueError: Gemini API key not found
   ```
   Solution: Ensure your `.env` file contains a valid `GEMINI_API_KEY`

2. **No PDFs Found**
   ```
   No PDF files found in input directory
   ```
   Solution: Add PDF files to the `input/` directory

3. **Upload Errors**
   ```
   Error uploading PDF: File too large
   ```
   Solution: Check Gemini API file size limits

### Debug Mode
Use `--verbose` flag to see detailed error messages and processing information.

## 📈 Performance Tips

1. **Batch Processing**: Use `--combine` for multiple PDFs to reduce API calls
2. **File Size**: Smaller PDFs process faster and use fewer API tokens
3. **Quality**: Well-structured PDFs with clear text yield better results

## 🤝 Contributing

This tool is designed for entomological research. Feel free to:
- Report issues with specific PDF types
- Suggest improvements to extraction prompts
- Contribute additional data validation rules

## 📄 License

This project is designed for research purposes. Please ensure compliance with Google Gemini API terms of service.

---

**Happy extracting! 🐝📊**

