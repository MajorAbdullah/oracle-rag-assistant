# Oracle RAG Assistant - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Using the Web Interface](#using-the-web-interface)
3. [Image Upload Guide](#image-upload-guide)
4. [Tips for Best Results](#tips-for-best-results)
5. [Troubleshooting](#troubleshooting)

## Getting Started

### First Time Setup

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Configure API Key**
Create a `.env` file:
```
GOOGLE_API_KEY=your-api-key-here
```

3. **Add Course Materials**
Place Oracle GenAI transcript files in `data/oracle_transcripts/`

4. **Build Knowledge Base**
```bash
python setup_oracle_kb.py
```

5. **Start the App**
```bash
streamlit run oracle_learning_ui.py
```

## Using the Web Interface

### Main Features

#### 1. Text Input
- Type or paste questions directly
- Supports multi-line MCQs
- Auto-completes with extracted image text

#### 2. Image Upload
- Upload screenshots of MCQs
- Supports: PNG, JPG, JPEG, WebP
- Automatic text extraction via Gemini Vision

#### 3. Camera Capture
- Take photos directly from device
- Useful for quick mobile captures
- Processes same as uploaded images

### Sidebar Controls

**Knowledge Base Stats**
- Shows total documents loaded
- Displays collection name

**Settings**
- Adjust number of sources (3-10)
- More sources = more comprehensive answers
- Fewer sources = faster responses

## Image Upload Guide

### Best Practices

**Image Quality:**
- ✅ Clear, high-resolution images
- ✅ Good lighting and contrast
- ✅ Centered and straight
- ✅ Typed/printed text
- ❌ Blurry or low quality
- ❌ Handwritten text (may not work well)
- ❌ Dark or shadowed images

**Content:**
- Full question visible
- All options clearly shown
- No obstruction or cutoff
- Single MCQ per image (for best results)

### Workflow

1. **Upload Image**
   - Click "📸 Upload MCQ Image"
   - Select your file
   - Or use 📷 camera button

2. **Auto-Extraction**
   - Text automatically extracted
   - Shows in text area
   - Success message appears

3. **Review & Edit**
   - Check extracted text
   - Edit if needed
   - Correct any OCR errors

4. **Get Answer**
   - Click "🚀 Get Answer"
   - Wait for processing
   - View detailed explanation

### Re-extraction

If extraction fails or is incorrect:
- Click "🔄 Re-extract Text"
- Try adjusting image quality
- Ensure good lighting

## Tips for Best Results

### For Text Questions

**Be Specific:**
```
❌ "Tell me about RAG"
✅ "What is Retrieval-Augmented Generation and how does it work?"
```

**Include Context:**
```
❌ "Explain embeddings"
✅ "Explain embedding models in the context of OCI Generative AI"
```

### For MCQ Questions

**Format Properly:**
```
Question: What happens when you delete a knowledge base in OCI Generative AI?

Options:
A. The knowledge base is permanently deleted
B. Only the metadata is removed
C. The knowledge base is marked inactive
D. The knowledge base is archived
```

**Include All Options:**
- Always include A, B, C, D (or more)
- Clear separation between options
- Complete text for each option

## Troubleshooting

### Common Issues

#### "No documents in knowledge base"
**Solution:**
1. Add transcripts to `data/oracle_transcripts/`
2. Run `python setup_oracle_kb.py`
3. Wait for processing to complete

#### "Error extracting text from image"
**Possible causes:**
- Image too blurry
- Poor lighting
- Handwritten text
- API quota exceeded

**Solutions:**
- Improve image quality
- Use better lighting
- Try typed/printed questions
- Check API quota

#### "API quota exceeded"
**Solution:**
- Wait for quota reset (usually 24 hours)
- Or upgrade Google AI plan

#### Text not appearing after extraction
**Solution:**
- Click "🔄 Re-extract Text"
- Refresh the page
- Try re-uploading the image

### Getting Help

If issues persist:
1. Check console logs for errors
2. Verify API key is correct
3. Ensure all dependencies installed
4. Try with a simple text question first

## Advanced Usage

### Adjusting Retrieval Settings

**More Sources (7-10):**
- More comprehensive answers
- Better for complex questions
- Slower response time

**Fewer Sources (3-4):**
- Faster responses
- Good for simple questions
- More focused answers

### Keyboard Shortcuts

- `Ctrl/Cmd + Enter` in text area: Submit question
- `Esc`: Clear focus
- Refresh page: Reset state

## Example Use Cases

### 1. Study Session
- Upload MCQ screenshots
- Get detailed explanations
- Review source materials

### 2. Quick Lookup
- Type question directly
- Get instant answers
- Check citations

### 3. Practice Tests
- Load multiple MCQs
- Get explanations
- Learn from mistakes

### 4. Concept Review
- Ask conceptual questions
- Deep dive into topics
- Explore related concepts

## Performance Tips

- **Clear cache periodically** (Settings → Clear Cache)
- **Use specific questions** for faster results
- **Upload clear images** to avoid re-extraction
- **Adjust source count** based on needs

---

For more information, visit the [GitHub repository](https://github.com/YOUR_USERNAME/oracle-rag-assistant).
