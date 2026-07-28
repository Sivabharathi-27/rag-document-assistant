import re
from src.utils.logger import setup_logger

logger = setup_logger("text_cleaner")

def clean_text(raw_text: str) -> str:
    """
    Sanitizes raw text extracted from PDF pages.
    
    Input:
        raw_text (str): Raw string text extracted directly from PyMuPDF.
    Output:
        str: Cleaned, normalized string text.
    Purpose:
        Removes PDF extraction noise, hyphenated line-breaks, extra whitespaces,
        and unprintable characters to improve chunking and embedding quality.
    Logic:
        1. Replaces hyphens at line endings (e.g., "im- \n plement" -> "implement").
        2. Normalizes multiple newlines to single newlines.
        3. Replaces multiple spaces or tabs with a single space.
        4. Strips leading and trailing whitespace.
    """
    if not raw_text:
        return ""
    
    # Rejoin hyphenated words split across lines (e.g. "com-\n plete" -> "complete")
    cleaned = re.sub(r'(\w+)-\s*\n\s*(\w+)', r'\1\2', raw_text)
    
    # Replace single line breaks with spaces (preserves natural text flow across lines)
    cleaned = re.sub(r'(?<!\n)\n(?!\n)', ' ', cleaned)
    
    # Replace multiple newlines (paragraph boundaries) with a single blank newline
    cleaned = re.sub(r'\n+', '\n\n', cleaned)
    
    # Replace multiple spaces or tabs with a single space
    cleaned = re.sub(r'[ \t]+', ' ', cleaned)
    
    # Return trimmed string
    return cleaned.strip()