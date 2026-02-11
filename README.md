# Oracle RAG Assistant

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F00?style=for-the-badge&logo=databricks&logoColor=white)](https://www.trychroma.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

A Retrieval-Augmented Generation (RAG) system for learning Oracle Cloud Infrastructure (OCI) Generative AI concepts. Features include a web UI with image OCR support for extracting and analyzing Multiple Choice Questions (MCQs) from images.

---

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [How It Works](#how-it-works)
- [Course Coverage](#course-coverage)
- [Deployment](#deployment)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- **Text-based Q&A**: Ask questions about Oracle GenAI concepts
- **Image OCR**: Upload MCQ screenshots and extract text automatically
- **Camera Support**: Take photos directly from your device
- **AI-Powered**: Uses Google Gemini 2.5 Flash for vision and text generation
- **RAG System**: Retrieves relevant information from 430+ Oracle course documents
- **Source Citations**: Shows which documents were used for each answer
- **Interactive UI**: Clean Streamlit interface for easy interaction

---

## Installation

### Prerequisites

- Python 3.9 or higher
- Google API Key (for Gemini AI)

### Setup

1. **Clone the repository:**
```bash
git clone https://github.com/MajorAbdullah/Image-rag-assistant.git
cd Image-rag-assistant
```

2. **Create a virtual environment:**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up your Google API Key:**

Create a `.env` file in the project root:
```bash
echo "GOOGLE_API_KEY=your-api-key-here" > .env
```

Or export it as an environment variable:
```bash
export GOOGLE_API_KEY="your-api-key-here"
```

Get your API key from: [Google AI Studio](https://makersuite.google.com/app/apikey)

5. **Add Oracle course transcripts:**

Place your Oracle GenAI course transcript files (`.txt` format) in the `data/oracle_transcripts/` directory.

6. **Build the knowledge base:**
```bash
python setup_oracle_kb.py
```

This will:
- Process all transcript files
- Generate embeddings
- Create a vector database
- Store it in `data/oracle_vector_db/`

---

## Quick Start

### Start the Web UI

```bash
streamlit run oracle_learning_ui.py
```

The app will open in your browser at `http://localhost:8501`

### Using the Application

**Three ways to ask questions:**

1. **Type directly** - Enter your question in the text area
2. **Upload an image** - Click "Upload MCQ Image" and select a file
3. **Take a photo** - Click the camera button to capture an image

**Example questions:**
- "What is RAG in the context of LLMs?"
- "Explain the difference between fine-tuning and RAG"
- "What are embedding models in OCI GenAI?"

---

## Usage

### Text Questions

```
Simply type your question in the text area:
"What is Retrieval-Augmented Generation?"
```

### MCQ Questions

```
Which of the following is true about RAG?
A. It requires fine-tuning the LLM
B. It retrieves relevant documents at runtime
C. It only works with images
D. It increases hallucinations
```

### Image Upload

1. Click "Upload MCQ Image"
2. Select an image containing an MCQ
3. The AI will extract the text automatically
4. Review and edit if needed
5. Click "Get Answer"

---

## Project Structure

```
Image-rag-assistant/
├── oracle_learning_ui.py      # Streamlit web interface (main app)
├── setup_oracle_kb.py         # Knowledge base setup script
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── verify_setup.py            # Setup verification utility
├── start.sh                   # Quick start shell script
├── .env.example               # Environment variable template
├── .env                       # Environment variables (create this)
├── modules/
│   ├── __init__.py
│   └── oracle_learning_rag.py # RAG engine implementation
├── utils/
│   └── embeddings.py          # Embedding generation utilities
├── data/
│   ├── oracle_transcripts/    # Course transcript files (.txt)
│   └── oracle_vector_db/      # Vector database (auto-generated)
├── docs/
│   └── USER_GUIDE.md          # Detailed user guide
├── .streamlit/                # Streamlit configuration
├── DEPLOYMENT.md              # Deployment instructions
├── CONTRIBUTING.md            # Contribution guidelines
├── QUICK_DEPLOY.md            # Quick deployment guide
├── PROJECT_SUMMARY.md         # Project overview
├── LICENSE
└── README.md
```

---

## Configuration

Edit `config.py` to customize:

```python
# Model settings
GEMINI_MODEL = "gemini-2.5-flash"
GEMINI_VISION_MODEL = "gemini-2.5-flash"
EMBEDDING_MODEL = "models/embedding-001"

# RAG settings
COLLECTION_NAME = "oracle_genai_learning"
CHUNK_SIZE = 800
CHUNK_OVERLAP = 200
DEFAULT_N_RESULTS = 5
```

---

## How It Works

### Architecture

```
User Input (Text/Image)
    |
[If Image] --> Gemini Vision API --> Extract MCQ Text
    |
Query Processing
    |
Embedding Generation (Gemini)
    |
Vector Search (ChromaDB)
    |
Context Retrieval (Top K documents)
    |
Answer Generation (Gemini LLM)
    |
Response + Source Citations
```

### Technology Stack

| Technology | Purpose |
|---|---|
| **Streamlit** | Web UI framework |
| **Google Gemini** | Vision and text generation (2.5 Flash) |
| **ChromaDB** | Vector database for RAG |
| **Pillow (PIL)** | Image processing |
| **Rich** | Beautiful console output |

### RAG Pipeline

1. **Document Processing**: Transcripts are chunked into 800-character segments with 200-character overlap
2. **Embedding Generation**: Each chunk is converted to embeddings using Gemini's embedding model
3. **Vector Storage**: Embeddings stored in ChromaDB for fast similarity search
4. **Query Processing**: User questions are embedded and matched against stored chunks
5. **Context Retrieval**: Top 5 most relevant chunks are retrieved
6. **Answer Generation**: Gemini generates answers based on retrieved context

---

## Course Coverage

The knowledge base includes Oracle GenAI course materials covering:

- Large Language Models (LLMs) fundamentals
- Retrieval-Augmented Generation (RAG)
- Fine-tuning and custom models
- Embedding models
- Prompt engineering
- OCI Generative AI services
- Oracle Database 23ai integration
- LangChain application development
- And more...

---

## Deployment

Multiple deployment options are available:

- **Local**: Run directly with `streamlit run oracle_learning_ui.py`
- **Streamlit Cloud**: Deploy using Streamlit's cloud hosting
- **Custom Server**: Deploy on any server with Python support

For detailed deployment instructions, see:
- [DEPLOYMENT.md](DEPLOYMENT.md) - Full deployment guide
- [QUICK_DEPLOY.md](QUICK_DEPLOY.md) - Quick deployment steps

You can also use the provided start script:
```bash
./start.sh
```

---

## Troubleshooting

### "GOOGLE_API_KEY not found"
- Ensure you've set the API key in `.env` file or as environment variable
- Restart your terminal after setting environment variables

### "No documents in the knowledge base"
- Run `python setup_oracle_kb.py` to build the knowledge base
- Ensure transcript files are in `data/oracle_transcripts/`

### Image extraction fails
- Ensure image is clear and readable
- Try re-extracting with the refresh button
- Check that your API key has vision API access

### API quota exceeded
- You've hit the free tier limit
- Wait for quota reset or upgrade your API plan

### Verify your setup
```bash
python verify_setup.py
```

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed contribution guidelines.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Oracle Cloud Infrastructure for the GenAI course materials
- Google for the Gemini API
- The open-source community for the amazing tools

## Contact

For questions or support, please open an issue on [GitHub](https://github.com/MajorAbdullah/Image-rag-assistant/issues).

---

**Built by [Major Abdullah](https://github.com/MajorAbdullah) for Oracle GenAI learners**
