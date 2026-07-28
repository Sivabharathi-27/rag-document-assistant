import streamlit as st
from pathlib import Path

from src.utils.file_utils import save_uploaded_file
from src.ingestion.pdf_loader import extract_text_from_pdf
from src.ingestion.text_cleaner import clean_text
from src.utils.logger import setup_logger

logger = setup_logger("streamlit_app")

# Page Configuration
st.set_page_config(
    page_title="RAG Document QA Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 RAG Document QA Assistant")
st.caption("Milestone 1: PDF Ingestion & Text Extraction")

# Sidebar for controls
st.sidebar.header("Document Upload")
uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF document",
    type=["pdf"],
    help="Upload a PDF document to extract and clean text."
)

if uploaded_file is not None:
    st.sidebar.success(f"File uploaded: {uploaded_file.name}")
    
    if st.sidebar.button("Process Document", type="primary"):
        with st.spinner("Processing PDF..."):
            try:
                # 1. Save uploaded file to local directory
                saved_path = save_uploaded_file(uploaded_file)
                
                # 2. Extract page-by-page text
                raw_pages = extract_text_from_pdf(saved_path)
                
                # 3. Clean page texts & assemble combined document text
                cleaned_pages = []
                full_raw_text = ""
                full_cleaned_text = ""
                
                for page in raw_pages:
                    c_text = clean_text(page["raw_text"])
                    cleaned_pages.append({
                        "page_number": page["page_number"],
                        "cleaned_text": c_text
                    })
                    full_raw_text += f"\n--- Page {page['page_number']} ---\n" + page["raw_text"]
                    full_cleaned_text += f"\n--- Page {page['page_number']} ---\n" + c_text
                
                # Store processed data in Streamlit Session State
                st.session_state["doc_processed"] = True
                st.session_state["file_name"] = uploaded_file.name
                st.session_state["num_pages"] = len(raw_pages)
                st.session_state["full_raw_text"] = full_raw_text
                st.session_state["full_cleaned_text"] = full_cleaned_text
                st.session_state["cleaned_pages"] = cleaned_pages
                
                st.success("Document successfully processed!")
                logger.info(f"Document '{uploaded_file.name}' processed successfully.")

            except Exception as e:
                st.error(f"Error processing PDF: {str(e)}")
                logger.error(f"Processing failed: {str(e)}")

# Display Area
if st.session_state.get("doc_processed", False):
    st.subheader(f"📄 Document Summary: {st.session_state['file_name']}")
    
    col1, col2 = st.columns(2)
    col1.metric("Total Pages", st.session_state["num_pages"])
    col2.metric("Total Cleaned Characters", len(st.session_state["full_cleaned_text"]))
    
    st.divider()
    
    # Side-by-side text preview: Raw vs Cleaned
    tab1, tab2 = st.tabs(["✨ Cleaned Text Preview", "🔍 Raw Extracted Text"])
    
    with tab1:
        st.write("This clean text will be fed into the chunking engine in Milestone 2.")
        st.text_area(
            label="Cleaned Text",
            value=st.session_state["full_cleaned_text"][:4000] + ("..." if len(st.session_state["full_cleaned_text"]) > 4000 else ""),
            height=400,
            disabled=True
        )
        
    with tab2:
        st.write("Raw output straight from PyMuPDF before text normalization.")
        st.text_area(
            label="Raw Text",
            value=st.session_state["full_raw_text"][:4000] + ("..." if len(st.session_state["full_raw_text"]) > 4000 else ""),
            height=400,
            disabled=True
        )
else:
    st.info("👈 Upload a PDF document in the sidebar to get started.")