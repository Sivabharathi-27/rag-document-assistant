from pathlib import Path
from typing import List, Dict, Any
import fitz  # PyMuPDF
from src.utils.logger import setup_logger

logger = setup_logger("pdf_loader")

def extract_text_from_pdf(file_path: Path) -> List[Dict[str, Any]]:
    """
    Extracts text page-by-page from a PDF document using PyMuPDF.
    
    Input:
        file_path (Path): System path to the PDF document.
    Output:
        List[Dict[str, Any]]: List of dictionaries, where each dict contains:
                              - "page_number": int (1-indexed)
                              - "raw_text": str
    Purpose:
        Extracts structured page content while preserving metadata (page numbers)
        for downstream citation and grounding.
    Logic:
        1. Opens the PDF document using fitz.open().
        2. Iterates over each page and calls page.get_text("text").
        3. Appends page number and text to a results list.
    """
    if not file_path.exists():
        logger.error(f"File not found at path: {file_path}")
        raise FileNotFoundError(f"PDF file does not exist at {file_path}")
        
    extracted_pages = []
    
    try:
        doc = fitz.open(file_path)
        logger.info(f"Successfully opened PDF '{file_path.name}' ({len(doc)} pages)")
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text("text")
            
            extracted_pages.append({
                "page_number": page_num + 1,
                "raw_text": text
            })
            
        doc.close()
        return extracted_pages

    except Exception as e:
        logger.error(f"Error extracting text from PDF '{file_path.name}': {str(e)}")
        raise e