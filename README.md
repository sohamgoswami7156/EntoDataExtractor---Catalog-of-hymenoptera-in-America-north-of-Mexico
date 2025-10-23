# 🐝 Entomological Data Extractor

A Python-based system that uses Google Gemini API to extract structured entomological data from PDF documents and text files, converting them to CSV format with automatic common name conversion.

## 🎯 Overview

This tool processes entomological documents containing pollinator-plant interaction data and extracts structured information using Google's Gemini AI model. The system handles both PDFs and text files, with Gemini performing all text extraction and interpretation internally, plus automatic conversion of scientific plant names to common names.

## 📋 Features

- **Direct File Processing**: Uploads PDFs and text files directly to Gemini API (no local OCR required)
- **Structured Data Extraction**: Extracts pollinator-plant interactions with standardized fields
- **Automatic Common Name Conversion**: Converts scientific plant names to common names using botanical knowledge
- **CSV Output**: Generates clean, structured CSV files with proper formatting
- **Batch Processing**: Process multiple files at once
- **Comprehensive Logging**: Tracks all API responses and extraction history
- **Duplicate Removal**: Automatically removes duplicate records
- **Flexible Output**: Individual or combined CSV generation
- **Large File Support**: Handles large files with automatic splitting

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

## 🚀 Step-by-Step Usage Guide

### **Step 1: Installation & Setup**

#### 1.1 Install Dependencies
```bash
# Navigate to the project directory
cd entomology_extractor

# Install required Python packages
pip install -r requirements.txt
```

#### 1.2 Get Your Gemini API Key
1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Create a new API key
4. Copy the API key (starts with `AIza...`)

#### 1.3 Configure API Key
```bash
# Run the setup script (recommended)
python setup.py

# OR manually create the .env file
echo "GEMINI_API_KEY=your_actual_api_key_here" > config/.env
```

#### 1.4 Test Installation
```bash
# Run the test suite to verify everything works
python test.py
```

### **Step 2: Prepare Your Files**

#### 2.1 Supported File Types
- **PDF files** (`.pdf`) - Multi-page documents
- **Text files** (`.txt`) - Plain text documents

#### 2.2 File Placement
Place your files in the `input/` directory:
```bash
# Copy your files to the input directory
cp /path/to/your/document.pdf input/
cp /path/to/your/document.txt input/
```

#### 2.3 Large Files (>20MB)
If your file is very large, split it first:
```bash
# Split large files into smaller chunks
python split_large_file.py input/your_large_file.txt
```

### **Step 3: Run Extraction**

#### 3.1 Basic Usage
```bash
# Process all files in input directory
python main.py

# Process a specific file
python main.py --input your_file.pdf

# Process with custom output name
python main.py --input your_file.txt --output my_results.csv
```

#### 3.2 Advanced Options
```bash
# Combine all results into one CSV
python main.py --combine

# Enable verbose logging for debugging
python main.py --verbose

# Process files from different directories
python main.py --input-dir /path/to/files --output-dir /path/to/results
```

### **Step 4: Check Results**

#### 4.1 Output Files
Results are saved in the `output/` directory:
```bash
# List all generated CSV files
ls -la output/

# View a specific result file
cat output/your_file_extracted.csv
```

#### 4.2 Logs
Check processing logs:
```bash
# View extraction history
cat logs/extraction_history/extraction.log

# View Gemini API responses
ls -la logs/gemini_responses/
```

### **Step 5: Understanding the Output**

#### 5.1 CSV Structure
Each CSV contains these columns:
- **Higher/Pollinator**: Bee species (e.g., "Andrena krigiana")
- **Plant_Scientific_Name**: Latin plant name (e.g., "Solidago")
- **Plant_Common_Name**: Common name (e.g., "goldenrod")
- **Interaction_Type**: "visitsFlowersOf" or "collectsPollenOf"
- **Geographic_Range**: Distribution info (e.g., "Ariz., N. Mex.")
- **Specialization**: Ecological terms (e.g., "oligolectic")

#### 5.2 Example Output
```csv
Higher/Pollinator,Plant_Scientific_Name,Plant_Common_Name,Interaction_Type,Geographic_Range,Specialization
Andrena krigiana,Krigia biflora,two-flower dwarf dandelion,collectsPollenOf,"Conn. to Fla., west to Minn., Okla. and Tex.",oligolectic
Andrena levipes,Solidago,goldenrod,visitsFlowersOf,"Oreg., Calif.",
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
  -i, --input FILE           Process specific file (PDF or text)
  -o, --output FILE          Custom output CSV filename
  -k, --api-key KEY          Gemini API key (overrides .env)
  -v, --verbose              Enable verbose logging
  --input-dir DIR            Input directory (default: input)
  --output-dir DIR           Output directory (default: output)
  --combine                  Combine all data into single CSV
  -h, --help                 Show help message
```

## 🛠️ Troubleshooting

### **Common Issues & Solutions**

#### ❌ "Gemini API key not found"
**Solution:**
```bash
# Check if .env file exists and has correct content
cat config/.env

# If missing, create it:
echo "GEMINI_API_KEY=your_actual_api_key" > config/.env
```

#### ❌ "No PDF files found in input directory"
**Solution:**
```bash
# Check what files are in input directory
ls -la input/

# Add your files:
cp /path/to/your/file.pdf input/
cp /path/to/your/file.txt input/
```

#### ❌ "File too large" or "Missing required parameter"
**Solution:**
```bash
# Split large files first
python split_large_file.py input/your_large_file.txt

# Then process the chunks
python main.py --combine
```

#### ❌ "404 models/gemini-1.5-pro is not found"
**Solution:**
This is already fixed in the current version. If you see this error, make sure you're using the latest code.

#### ❌ Empty CSV output
**Possible causes:**
1. **File format not recognized** - Make sure your file contains entomological data
2. **No pollinator-plant interactions found** - Check if your text contains bee species and plant names
3. **API rate limits** - Wait a few minutes and try again

**Debug steps:**
```bash
# Enable verbose logging
python main.py --verbose

# Check the Gemini response logs
cat logs/gemini_responses/your_file_response.txt
```

### **Getting Help**

#### Check Logs
```bash
# View all logs
tail -f logs/extraction_history/extraction.log

# Check specific file processing
cat logs/gemini_responses/your_file_response.txt
```

#### Test Your Setup
```bash
# Run the test suite
python test.py

# Test with sample data
python test_text_extraction.py
```

#### Verify API Key
```bash
# Test API key manually
python -c "
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv('config/.env')
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
print('API key working!' if genai.list_models() else 'API key failed')
"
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

## ⚡ Quick Reference

### **Most Common Commands**
```bash
# Setup (first time only)
python setup.py
python test.py

# Basic usage
python main.py                                    # Process all files
python main.py --input my_file.txt               # Process specific file
python main.py --combine                          # Combine all results

# Large files
python split_large_file.py input/large_file.txt  # Split large file
python main.py --combine                          # Process all chunks

# Debugging
python main.py --verbose                          # Enable detailed logs
cat logs/gemini_responses/my_file_response.txt    # Check API response
```

### **File Locations**
- **Input files**: `input/` directory
- **Output CSVs**: `output/` directory  
- **Logs**: `logs/` directory
- **API key**: `config/.env` file

### **Expected Processing Time**
- **Small files** (<1MB): 10-30 seconds
- **Medium files** (1-10MB): 30 seconds - 2 minutes
- **Large files** (>10MB): Split first, then 2-5 minutes per chunk

### **Output Quality**
- **Scientific names**: Preserved exactly as written
- **Common names**: Automatically converted using botanical knowledge
- **Geographic ranges**: Extracted from text descriptions
- **Interaction types**: Classified as "visitsFlowersOf" or "collectsPollenOf"
- **Duplicates**: Automatically removed

## 📄 License

This project is designed for research purposes. Please ensure compliance with Google Gemini API terms of service.

---

**Happy extracting! 🐝📊**

