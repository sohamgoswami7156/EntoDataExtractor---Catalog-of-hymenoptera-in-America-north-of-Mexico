"""
CSV Output Handler for Entomological Data Extraction
Handles conversion of extracted data to CSV format with proper formatting
"""

import pandas as pd
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime

class CSVOutputHandler:
    """Handles CSV output generation for extracted entomological data"""
    
    def __init__(self, output_dir: Path):
        """
        Initialize the CSV output handler
        
        Args:
            output_dir: Directory to save CSV files
        """
        self.output_dir = output_dir
        self.output_dir.mkdir(exist_ok=True)
        self.logger = logging.getLogger(__name__)
        
        # Define the required column order
        self.column_order = [
            "Higher/Pollinator",
            "Plant_Scientific_Name", 
            "Plant_Common_Name",
            "Interaction_Type",
            "Geographic_Range",
            "Specialization"
        ]
    
    def clean_data(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Clean and validate the extracted data
        
        Args:
            data: List of extracted data dictionaries
            
        Returns:
            Cleaned list of data dictionaries
        """
        cleaned_data = []
        
        for record in data:
            cleaned_record = {}
            
            # Clean each field
            for key in self.column_order:
                value = record.get(key, "")
                
                # Convert to string and strip whitespace
                if value is None:
                    value = ""
                else:
                    value = str(value).strip()
                
                # Replace empty strings with dash for better readability
                # But keep Plant_Common_Name as empty if no common name is available
                if value == "" and key != "Plant_Common_Name":
                    value = "—"
                
                cleaned_record[key] = value
            
            # Only include records with valid pollinator names
            if cleaned_record["Higher/Pollinator"] != "—":
                cleaned_data.append(cleaned_record)
        
        return cleaned_data
    
    def remove_duplicates(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Remove duplicate records based on pollinator and plant combination
        
        Args:
            data: List of data dictionaries
            
        Returns:
            List with duplicates removed
        """
        seen = set()
        unique_data = []
        
        for record in data:
            # Create a key based on pollinator and plant combination
            key = (
                record["Higher/Pollinator"],
                record["Plant_Scientific_Name"],
                record["Interaction_Type"]
            )
            
            if key not in seen:
                seen.add(key)
                unique_data.append(record)
        
        self.logger.info(f"Removed {len(data) - len(unique_data)} duplicate records")
        return unique_data
    
    def generate_csv_filename(self, pdf_name: Optional[str] = None) -> str:
        """
        Generate appropriate CSV filename
        
        Args:
            pdf_name: Name of the source PDF (optional)
            
        Returns:
            Generated filename
        """
        if pdf_name:
            # Use PDF name as base
            base_name = Path(pdf_name).stem
            return f"{base_name}_extracted.csv"
        else:
            # Use timestamp for combined files
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            return f"entomological_data_extracted_{timestamp}.csv"
    
    def save_to_csv(self, data: List[Dict[str, Any]], filename: Optional[str] = None) -> Path:
        """
        Save extracted data to CSV file
        
        Args:
            data: List of extracted data dictionaries
            filename: Custom filename (optional)
            
        Returns:
            Path to the saved CSV file
        """
        if not data:
            self.logger.warning("No data to save")
            return None
        
        # Clean and deduplicate data
        cleaned_data = self.clean_data(data)
        unique_data = self.remove_duplicates(cleaned_data)
        
        # Generate filename if not provided
        if not filename:
            filename = self.generate_csv_filename()
        
        # Ensure .csv extension
        if not filename.endswith('.csv'):
            filename += '.csv'
        
        # Create DataFrame
        df = pd.DataFrame(unique_data)
        
        # Reorder columns to match specification
        df = df[self.column_order]
        
        # Save to CSV
        output_path = self.output_dir / filename
        
        try:
            df.to_csv(output_path, index=False, encoding='utf-8')
            self.logger.info(f"Successfully saved {len(unique_data)} records to {output_path}")
            return output_path
            
        except Exception as e:
            self.logger.error(f"Error saving CSV file: {str(e)}")
            raise
    
    def save_combined_csv(self, all_data: List[Dict[str, Any]], pdf_names: List[str]) -> Path:
        """
        Save combined data from multiple PDFs to a single CSV
        
        Args:
            all_data: Combined list of all extracted data
            pdf_names: List of source PDF names
            
        Returns:
            Path to the saved CSV file
        """
        if not all_data:
            self.logger.warning("No data to save")
            return None
        
        # Generate filename for combined data
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"combined_extracted_data_{timestamp}.csv"
        
        # Add source PDF information to each record
        enhanced_data = []
        for record in all_data:
            # Add source information
            record["Source_PDF"] = "; ".join(pdf_names)
            enhanced_data.append(record)
        
        # Update column order to include source
        enhanced_column_order = self.column_order + ["Source_PDF"]
        
        # Clean and deduplicate
        cleaned_data = self.clean_data(enhanced_data)
        unique_data = self.remove_duplicates(cleaned_data)
        
        # Create DataFrame
        df = pd.DataFrame(unique_data)
        df = df[enhanced_column_order]
        
        # Save to CSV
        output_path = self.output_dir / filename
        
        try:
            df.to_csv(output_path, index=False, encoding='utf-8')
            self.logger.info(f"Successfully saved {len(unique_data)} combined records to {output_path}")
            return output_path
            
        except Exception as e:
            self.logger.error(f"Error saving combined CSV file: {str(e)}")
            raise
    
    def create_summary_report(self, data: List[Dict[str, Any]], pdf_names: List[str]) -> str:
        """
        Create a summary report of the extraction process
        
        Args:
            data: List of extracted data
            pdf_names: List of processed PDF names
            
        Returns:
            Summary report string
        """
        if not data:
            return "No data extracted."
        
        # Basic statistics
        total_records = len(data)
        unique_pollinators = len(set(record["Higher/Pollinator"] for record in data if record["Higher/Pollinator"] != "—"))
        unique_plants = len(set(record["Plant_Scientific_Name"] for record in data if record["Plant_Scientific_Name"] != "—"))
        
        # Interaction type counts
        interaction_counts = {}
        for record in data:
            interaction = record["Interaction_Type"]
            if interaction != "—":
                interaction_counts[interaction] = interaction_counts.get(interaction, 0) + 1
        
        # Create summary
        summary = f"""
ENTOMOLOGICAL DATA EXTRACTION SUMMARY
=====================================

Source PDFs: {', '.join(pdf_names)}
Extraction Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

EXTRACTION STATISTICS:
- Total Records: {total_records}
- Unique Pollinators: {unique_pollinators}
- Unique Plants: {unique_plants}

INTERACTION TYPES:
"""
        
        for interaction_type, count in interaction_counts.items():
            summary += f"- {interaction_type}: {count} records\n"
        
        summary += f"""
COLUMN BREAKDOWN:
- Higher/Pollinator: Pollinator genus and species
- Plant_Scientific_Name: Latin name of associated plants
- Plant_Common_Name: Common names (when available)
- Interaction_Type: visitsFlowersOf or collectsPollenOf
- Geographic_Range: Geographic distribution information
- Specialization: Ecological specialization terms

Note: Empty fields are represented as "—" in the CSV output.
"""
        
        return summary

