# Contributing to Oracle RAG Assistant

First off, thank you for considering contributing to Oracle RAG Assistant! 🎉

## How Can I Contribute?

### Reporting Bugs

**Before Submitting a Bug Report:**
- Check the [issues](https://github.com/YOUR_USERNAME/oracle-rag-assistant/issues) for existing reports
- Verify the bug with the latest version

**How to Submit a Good Bug Report:**
- Use a clear, descriptive title
- Describe the exact steps to reproduce
- Provide specific examples
- Describe the behavior you observed and expected
- Include screenshots if applicable
- Note your environment (OS, Python version, etc.)

### Suggesting Enhancements

**Before Submitting:**
- Check if the enhancement has already been suggested
- Ensure it aligns with the project scope

**How to Submit a Good Enhancement Suggestion:**
- Use a clear, descriptive title
- Provide a detailed description of the suggested enhancement
- Explain why this enhancement would be useful
- List examples of how it would work

### Pull Requests

1. **Fork the Repository**
```bash
git clone https://github.com/YOUR_USERNAME/oracle-rag-assistant.git
cd oracle-rag-assistant
```

2. **Create a Branch**
```bash
git checkout -b feature/amazing-feature
```

3. **Make Your Changes**
- Follow the code style
- Add tests if applicable
- Update documentation

4. **Commit Your Changes**
```bash
git add .
git commit -m "Add some amazing feature"
```

5. **Push to Your Fork**
```bash
git push origin feature/amazing-feature
```

6. **Open a Pull Request**
- Provide a clear description
- Link any related issues
- Await review

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/oracle-rag-assistant.git

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your API key

# Build knowledge base
python setup_oracle_kb.py

# Run the app
streamlit run oracle_learning_ui.py
```

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions
- Comment complex logic
- Keep functions focused and small

## Testing

Before submitting:
- Test with multiple MCQ images
- Verify text extraction works
- Check answer generation
- Ensure source citations appear
- Test error handling

## Documentation

- Update README.md if needed
- Add docstrings to new functions
- Update USER_GUIDE.md for new features
- Include code comments

## Community

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow

## Questions?

Feel free to open an issue for:
- Clarification on contribution process
- Help with setup
- Feature discussions

Thank you for contributing! 🙏
