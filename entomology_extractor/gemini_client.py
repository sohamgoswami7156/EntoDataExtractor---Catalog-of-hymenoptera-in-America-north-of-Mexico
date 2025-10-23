"""
Gemini API Client for Entomological Data Extraction
Handles PDF upload and structured data extraction using Google Gemini API
"""

import os
import json
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv(Path(__file__).parent.parent / "config" / ".env")

class GeminiEntomologyExtractor:
    """Client for extracting entomological data from PDFs using Gemini API"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Gemini client
        
        Args:
            api_key: Gemini API key. If None, loads from environment variable
        """
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError("Gemini API key not found. Please set GEMINI_API_KEY in your .env file")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
        
        # Setup logging
        self.setup_logging()
        
    def setup_logging(self):
        """Setup logging for the extraction process"""
        log_dir = Path(__file__).parent / "logs"
        log_dir.mkdir(exist_ok=True)
        
        # Setup main logger
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_dir / "extraction_history" / "extraction.log"),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def create_extraction_prompt(self) -> str:
        """
        Create the structured prompt for entomological data extraction
        
        Returns:
            Formatted prompt string for Gemini
        """
        return """
You are an entomological data extraction system with botanical knowledge.
Read the attached document (PDF or text file), which contains descriptions of bee and pollinator species and their floral interactions.
For each pollinator mentioned, extract all instances of plant species they visit or collect pollen from, along with relevant details.

Output your results as JSON with these exact keys:

Higher/Pollinator
Plant_Scientific_Name
Plant_Common_Name
Interaction_Type
Geographic_Range
Specialization

Rules:
- Use visitsFlowersOf if the text says "visits flowers of", "forages on", "seen on", "feeds on", "nectar from", etc.
- Use collectsPollenOf if the text specifically mentions pollen collection or "collects pollen from"
- If multiple plants are mentioned for the same pollinator, output multiple JSON objects
- Keep Latin names and capitalization exact as they appear in the text
- Extract geographic range information when mentioned (e.g., "Arizona", "California", "Southwestern USA")
- Extract specialization terms like "oligolectic", "polylectic", "specialist", "generalist"
- For each unique pollinator-plant interaction, create a separate JSON object
- Look for species names in the format "Genus species" (e.g., "Andrena krigiana")

IMPORTANT - Common Name Conversion:
- For each Plant_Scientific_Name, provide the most common/common English name if you know it
- Use your botanical knowledge to convert scientific names to common names
- Examples:
  * Aster → aster, starwort
  * Solidago → goldenrod
  * Coreopsis → tickseed, coreopsis
  * Gaillardia → blanket flower, gaillardia
  * Monarda → bee balm, wild bergamot
  * Cirsium → thistle
  * Heliopsis → false sunflower, oxeye
  * Baileya → desert marigold
  * Erigeron → fleabane
  * Aplopappus → goldenweed
  * Chrysothamnus → rabbitbrush
  * Gutierrezia → snakeweed, matchweed
  * Grindelia → gumweed
  * Helianthus → sunflower
  * Viguiera → goldeneye
  * Pectis → chinchweed
  * Heterotheca → camphorweed
  * Eupatorium → joe-pye weed, boneset
  * Fagopyrum → buckwheat
  * Crotalaria → rattlebox
  * Lasthenia → goldfields
  * Linanthus → flaxflower
  * Arenaria → sandwort
  * Cryptantha → cryptantha, forget-me-not
  * Gilia → gilia, bird's-eye gilia
  * Phacelia → phacelia, scorpionweed
- If you don't know the common name, leave Plant_Common_Name as empty string
- If multiple common names exist, use the most widely recognized one

Example output format:
[
  {
    "Higher/Pollinator": "Andrena krigiana",
    "Plant_Scientific_Name": "Krigia biflora",
    "Plant_Common_Name": "two-flower dwarf dandelion",
    "Interaction_Type": "collectsPollenOf",
    "Geographic_Range": "Conn. to Fla., west to Minn., Okla. and Tex.",
    "Specialization": "oligolectic"
  }
]

Please extract all pollinator-plant interactions from the document and return them as a JSON array.
"""
    
    def upload_file_to_gemini(self, file_path: Path) -> Any:
        """
        Upload file (PDF or text) to Gemini for processing
        
        Args:
            file_path: Path to the file (PDF or text)
            
        Returns:
            Gemini file object
        """
        try:
            self.logger.info(f"Uploading file: {file_path.name}")
            
            # For text files, we'll read the content and send it directly
            if file_path.suffix.lower() == '.txt':
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                # Return the content directly instead of uploading
                return content
            else:
                # For PDFs and other files, use the upload method
                uploaded_file = genai.upload_file(path=str(file_path))
                self.logger.info(f"Successfully uploaded: {uploaded_file.name}")
                return uploaded_file
                
        except Exception as e:
            self.logger.error(f"Error uploading file {file_path.name}: {str(e)}")
            raise
    
    def extract_data_from_file(self, file_path: Path) -> List[Dict[str, Any]]:
        """
        Extract entomological data from a file (PDF or text) using Gemini
        
        Args:
            file_path: Path to the file (PDF or text)
            
        Returns:
            List of extracted data dictionaries
        """
        try:
            # Upload file to Gemini or get content
            uploaded_content = self.upload_file_to_gemini(file_path)
            
            # Create the extraction prompt
            prompt = self.create_extraction_prompt()
            
            # Generate content with Gemini
            self.logger.info("Sending extraction request to Gemini...")
            
            if isinstance(uploaded_content, str):
                # For text files, send the content directly
                response = self.model.generate_content([prompt, uploaded_content])
            else:
                # For uploaded files (PDFs), use the file object
                response = self.model.generate_content([prompt, uploaded_content])
            
            # Log the raw response
            self.log_response(file_path.name, response.text)
            
            # Parse the JSON response
            extracted_data = self.parse_gemini_response(response.text)
            
            # Clean up uploaded file if it's a file object
            if hasattr(uploaded_content, 'name'):
                genai.delete_file(uploaded_content.name)
            
            self.logger.info(f"Successfully extracted {len(extracted_data)} records from {file_path.name}")
            return extracted_data
            
        except Exception as e:
            self.logger.error(f"Error extracting data from {file_path.name}: {str(e)}")
            raise
    
    def extract_data_from_pdf(self, pdf_path: Path) -> List[Dict[str, Any]]:
        """
        Extract entomological data from a PDF using Gemini (legacy method)
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            List of extracted data dictionaries
        """
        return self.extract_data_from_file(pdf_path)
    
    def parse_gemini_response(self, response_text: str) -> List[Dict[str, Any]]:
        """
        Parse Gemini response and extract JSON data
        
        Args:
            response_text: Raw response text from Gemini
            
        Returns:
            List of parsed data dictionaries
        """
        try:
            # Try to find JSON in the response
            json_start = response_text.find('[')
            json_end = response_text.rfind(']') + 1
            
            if json_start == -1 or json_end == 0:
                self.logger.warning("No JSON array found in response")
                return []
            
            json_text = response_text[json_start:json_end]
            parsed_data = json.loads(json_text)
            
            # Validate the structure
            validated_data = []
            required_keys = ["Higher/Pollinator", "Plant_Scientific_Name", "Plant_Common_Name", 
                           "Interaction_Type", "Geographic_Range", "Specialization"]
            
            for item in parsed_data:
                if isinstance(item, dict):
                    # Ensure all required keys exist
                    validated_item = {}
                    for key in required_keys:
                        validated_item[key] = item.get(key, "")
                    validated_data.append(validated_item)
            
            return validated_data
            
        except json.JSONDecodeError as e:
            self.logger.error(f"Error parsing JSON response: {str(e)}")
            self.logger.error(f"Response text: {response_text[:500]}...")
            return []
        except Exception as e:
            self.logger.error(f"Unexpected error parsing response: {str(e)}")
            return []
    
    def log_response(self, pdf_name: str, response_text: str):
        """
        Log Gemini response to file
        
        Args:
            pdf_name: Name of the processed PDF
            response_text: Response text from Gemini
        """
        try:
            log_dir = Path(__file__).parent / "logs" / "gemini_responses"
            log_file = log_dir / f"{Path(pdf_name).stem}_response.txt"
            
            with open(log_file, 'w', encoding='utf-8') as f:
                f.write(f"PDF: {pdf_name}\n")
                f.write("=" * 50 + "\n")
                f.write(response_text)
                
            self.logger.info(f"Response logged to: {log_file}")
            
        except Exception as e:
            self.logger.error(f"Error logging response: {str(e)}")
    
    def process_multiple_pdfs(self, input_dir: Path) -> List[Dict[str, Any]]:
        """
        Process all PDF files in the input directory
        
        Args:
            input_dir: Directory containing PDF files
            
        Returns:
            Combined list of all extracted data
        """
        pdf_files = list(input_dir.glob("*.pdf"))
        
        if not pdf_files:
            self.logger.warning(f"No PDF files found in {input_dir}")
            return []
        
        all_extracted_data = []
        
        for pdf_file in pdf_files:
            self.logger.info(f"Processing: {pdf_file.name}")
            try:
                extracted_data = self.extract_data_from_pdf(pdf_file)
                all_extracted_data.extend(extracted_data)
            except Exception as e:
                self.logger.error(f"Failed to process {pdf_file.name}: {str(e)}")
                continue
        
        self.logger.info(f"Total records extracted: {len(all_extracted_data)}")
        return all_extracted_data
