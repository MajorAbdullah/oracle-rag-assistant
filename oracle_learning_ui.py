#!/usr/bin/env python3
"""
Oracle Learning Assistant - Streamlit UI with Image OCR Support
Supports both text input and image upload for MCQ questions
"""

import streamlit as st
from PIL import Image
import google.generativeai as genai
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))
from modules.oracle_learning_rag import OracleLearningRAG
from config import GOOGLE_API_KEY

# Page configuration
st.set_page_config(
    page_title="Oracle GenAI Learning Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stAlert {
        margin-top: 1rem;
    }
    .source-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def initialize_rag():
    """Initialize the Oracle Learning RAG engine (cached)."""
    return OracleLearningRAG(api_key=GOOGLE_API_KEY)


@st.cache_resource
def initialize_vision_model():
    """Initialize Gemini Vision model (cached)."""
    genai.configure(api_key=GOOGLE_API_KEY)
    # Use gemini-pro-vision or gemini-1.5-flash for image analysis
    return genai.GenerativeModel('gemini-2.5-flash')


def extract_mcq_from_image(image, vision_model):
    """
    Extract MCQ question and options from an uploaded image using Gemini Vision.
    
    Args:
        image: PIL Image object
        vision_model: Gemini Vision model instance
        
    Returns:
        Extracted text containing the question and options
    """
    prompt = """You are an expert at extracting Multiple Choice Questions (MCQs) from images.

Please extract the question and all answer options from this image.

Format the output as:
Question: [the question text]

Options:
A. [option A text]
B. [option B text]
C. [option C text]
D. [option D text]
[... and so on for all options]

If there are any diagrams or visual elements referenced in the question, describe them briefly.
Extract the text exactly as it appears in the image, maintaining proper formatting.

If this is not an MCQ or if the image is unclear, just say "Unable to extract MCQ from image."
"""
    
    try:
        # Convert image to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Generate content with retry logic
        max_retries = 3
        for attempt in range(max_retries):
            try:
                response = vision_model.generate_content([prompt, image])
                return response.text
            except Exception as retry_error:
                if attempt < max_retries - 1:
                    import time
                    time.sleep(1)  # Wait before retry
                    continue
                else:
                    raise retry_error
                    
    except Exception as e:
        error_msg = str(e)
        if "403" in error_msg:
            return "Error: Unable to access the vision API. Please check your API key permissions."
        elif "quota" in error_msg.lower():
            return "Error: API quota exceeded. Please try again later."
        else:
            return f"Error extracting text from image: {error_msg}"


def main():
    """Main Streamlit application."""
    
    # Header
    st.markdown('<p class="main-header">🎓 Oracle GenAI Learning Assistant</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Ask questions or upload MCQ images to get detailed explanations</p>', unsafe_allow_html=True)
    
    # Initialize models
    with st.spinner("🔧 Initializing AI learning engine..."):
        try:
            rag = initialize_rag()
            vision_model = initialize_vision_model()
            st.success("✅ Learning engine ready!")
        except Exception as e:
            st.error(f"❌ Failed to initialize: {str(e)}")
            st.stop()
    
    # Sidebar for stats and settings
    with st.sidebar:
        st.header("📊 Knowledge Base Stats")
        stats = rag.get_stats()
        st.metric("Total Documents", stats['total_documents'])
        st.info(f"**Collection:** {stats['collection_name']}")
        
        st.divider()
        
        st.header("⚙️ Settings")
        n_results = st.slider("Number of sources to retrieve", 3, 10, 5)
        
        st.divider()
        
        st.header("ℹ️ How to Use")
        st.markdown("""
        **Three ways to ask:**
        
        1. 📝 **Type** your question directly
        2. 📸 **Upload** an MCQ image
        3. 📷 **Take a photo** with your camera
        
        The AI will:
        - Extract text from images
        - Search 430+ Oracle docs
        - Provide detailed answers
        - Show source citations
        """)
    
    # Main content area - unified interface
    st.subheader("Ask a Question or Upload MCQ Image")
    
    # Initialize session state for extracted text
    if 'extracted_text' not in st.session_state:
        st.session_state.extracted_text = ""
    if 'show_image' not in st.session_state:
        st.session_state.show_image = None
    if 'last_file_id' not in st.session_state:
        st.session_state.last_file_id = None
    
    # Image upload section with camera button
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        uploaded_file = st.file_uploader(
            "📸 Upload MCQ Image (Optional)",
            type=['png', 'jpg', 'jpeg', 'webp'],
            help="Upload a clear image of an MCQ question - the AI will extract and analyze it",
            label_visibility="collapsed"
        )
    
    with col2:
        if st.button("🗑️ Clear Image", width="stretch", disabled=uploaded_file is None):
            st.session_state.extracted_text = ""
            st.session_state.show_image = None
            st.session_state.last_file_id = None
            st.rerun()
    
    with col3:
        camera_input = st.camera_input("📷 Take Photo", label_visibility="collapsed")
    
    # Handle camera input
    if camera_input is not None:
        uploaded_file = camera_input
    
    # Process uploaded image
    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file)
            st.session_state.show_image = image
            
            # Display image in expandable section
            with st.expander("📸 View Uploaded Image", expanded=False):
                st.image(image)
            
            # Check if this is a new file
            file_id = str(uploaded_file.name) if hasattr(uploaded_file, 'name') else str(id(uploaded_file))
            
            # Auto-extract for new files
            if st.session_state.last_file_id != file_id:
                with st.spinner("📝 Extracting text from image using Gemini Vision..."):
                    extracted_text = extract_mcq_from_image(image, vision_model)
                    
                    if "Unable to extract" in extracted_text or "Error" in extracted_text:
                        st.error(extracted_text)
                        st.session_state.extracted_text = ""
                    else:
                        st.session_state.extracted_text = extracted_text
                        st.session_state.last_file_id = file_id
                        st.success("✅ Text extracted successfully! Review and edit if needed:")
                        st.rerun()  # Rerun to update the text area
            else:
                # Show success message for already extracted text
                if st.session_state.extracted_text and "Error" not in st.session_state.extracted_text:
                    st.success("✅ Text extracted successfully! Review and edit if needed:")
            
            # Re-extract button
            if st.button("🔄 Re-extract Text"):
                with st.spinner("📝 Re-extracting text from image..."):
                    extracted_text = extract_mcq_from_image(image, vision_model)
                    
                    if "Unable to extract" in extracted_text or "Error" in extracted_text:
                        st.error(extracted_text)
                        st.session_state.extracted_text = ""
                    else:
                        st.session_state.extracted_text = extracted_text
                        st.success("✅ Text re-extracted successfully!")
                        st.rerun()
        
        except Exception as e:
            st.error(f"❌ Error processing image: {str(e)}")
    
    # Text input area - auto-filled with extracted text (no key for dynamic updates)
    question_input = st.text_area(
        "Enter your question or MCQ:",
        value=st.session_state.extracted_text,
        height=200,
        placeholder="Type your question here, or upload an image above...\n\nExample MCQ format:\n\nWhich of the following is true about RAG?\nA. It requires fine-tuning\nB. It retrieves relevant documents\nC. It only works with images\nD. It doesn't reduce hallucinations"
    )
    
    # Action buttons
    col1, col2, col3 = st.columns([2, 2, 6])
    with col1:
        ask_button = st.button("🚀 Get Answer", type="primary", width="stretch")
    with col2:
        if st.button("🗑️ Clear All", width="stretch"):
            st.session_state.extracted_text = ""
            st.session_state.show_image = None
            st.session_state.last_file_id = None
            st.rerun()
    
    # Process question
    if ask_button and question_input.strip():
        with st.spinner("🔍 Searching knowledge base and generating answer..."):
            result = rag.query(question_input, n_results=n_results, verbose=False)
            
            if result and result.get('answer'):
                st.divider()
                st.markdown("### 💡 Answer")
                st.markdown(result['answer'])
                
                # Display sources
                if result.get('citations'):
                    st.markdown("### 📚 Sources")
                    st.markdown('<div class="source-box">', unsafe_allow_html=True)
                    for i, citation in enumerate(sorted(result['citations']), 1):
                        st.markdown(f"**{i}.** {citation}")
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.warning("⚠️ No answer generated. Please try rephrasing your question.")
    
    elif ask_button:
        st.warning("⚠️ Please enter a question or upload an image first.")
    
    # Footer
    st.divider()
    st.markdown("""
        <div style='text-align: center; color: #888; font-size: 0.9rem;'>
            <p>Powered by Oracle GenAI Course Materials | Gemini AI | ChromaDB</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
