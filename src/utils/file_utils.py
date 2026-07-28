from pathlib import Path
from src.config.settings import UPLOADS_DIR
from src.utils.logger import setup_logger

logger = setup_logger("file_utils")

def save_uploaded_file(uploaded_file) -> Path:
    """
    Saves a Streamlit UploadedFile object to the local uploads directory.
    
    Input:
        uploaded_file (streamlit.runtime.uploaded_file_manager.UploadedFile): Streamlit file buffer.
    Output:
        Path: Path object pointing to the saved file on disk.
    Purpose:
        Persists uploaded file buffers so PyMuPDF can process them reliably from disk.
    Logic:
        1. Reads raw bytes from uploaded_file buffer.
        2. Constructs a target file path in UPLOADS_DIR.
        3. Writes bytes to file and returns target path.
    """
    try:
        file_path = UPLOADS_DIR / uploaded_file.name
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        logger.info(f"File successfully saved to: {file_path}")
        return file_path
    except Exception as e:
        logger.error(f"Failed to save uploaded file '{uploaded_file.name}': {str(e)}")
        raise e