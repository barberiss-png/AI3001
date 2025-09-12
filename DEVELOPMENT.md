# Development Guide - AI 300 Pharmacy Study App

This guide provides detailed information for developers working on the AI 300 Pharmacy Study App.

## 🏗️ Architecture Overview

The application is built using a modular architecture to support collaborative development:

### Core Components

1. **Main Application** (`app.py`)
   - Entry point for the Streamlit application
   - Orchestrates all modules
   - Handles page configuration and routing

2. **Data Layer** (`src/data_loader.py`)
   - Manages drug data loading and filtering
   - Handles JSON data parsing
   - Provides sample data for development

3. **UI Components** (`src/ui_components.py`)
   - Reusable UI components
   - Layout management
   - Component rendering functions

4. **Theme Management** (`src/theme_manager.py`)
   - Light/dark mode switching
   - CSS theme generation
   - Theme state management

## 🎨 Theme System

The app supports two themes:

### Dark Mode (Default)
- Black background with pink gradient containers
- White text on dark backgrounds
- Pink and green accent colors

### Light Mode
- White background with pink gradient containers
- Dark text on light backgrounds
- Same accent colors for consistency

### Adding New Themes

To add a new theme:

1. Update `get_theme_css()` in `src/theme_manager.py`
2. Add theme option to `render_theme_toggle()`
3. Update session state management

## 📊 Data Management

### Drug Data Structure

```python
{
    "id": 1,
    "name": "ACE Inhibitor",
    "generic": "Lisinopril",
    "brands": ["Prinivil", "Zestril"],
    "category": "Cardiovascular",
    "year": "P2",
    "semester": "Fall",
    "genre": "Pop",
    "dosage": "20-40mg daily",
    "indications": ["Hypertension", "Heart Failure"],
    "contraindications": ["Pregnancy", "Angioedema"],
    "side_effects": ["Dry Cough", "Hyperkalemia"],
    "lyrics": {
        "verse1": "...",
        "chorus": "...",
        "verse2": "..."
    }
}
```

### Adding New Drugs

1. Add drug data to `data/sample_drugs.json`
2. Follow the existing data structure
3. Include all required fields
4. Test with the application

## 🧩 Module Development

### Creating New Modules

1. **Create module file** in `src/` directory
2. **Add to imports** in `app.py`
3. **Follow naming conventions**:
   - Use snake_case for file names
   - Use descriptive names
   - Include docstrings

### Module Structure Template

```python
"""
Module description for AI 300 Pharmacy Study App
Brief description of module purpose
"""

import streamlit as st
from typing import List, Dict, Any

def function_name(param1: str, param2: int) -> Dict[str, Any]:
    """
    Function description
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    """
    # Implementation
    pass
```

## 🎵 Audio System (Future)

### Planned Audio Features

- Real audio playback for drug songs
- Audio controls (play, pause, seek, volume)
- Audio file management
- Playlist functionality

### Implementation Notes

- Use `pygame` or `pydub` for audio handling
- Store audio files in `data/audio/` directory
- Implement audio caching for performance
- Add audio visualization components

## 🎯 Quiz System (Future)

### Planned Quiz Features

- Multiple choice questions
- Fill-in-the-blank exercises
- Drug identification quizzes
- Progress tracking
- Score calculation

### Implementation Notes

- Create `src/quiz_system.py` module
- Use session state for quiz progress
- Implement question randomization
- Add difficulty levels

## 🃏 Flashcard System (Future)

### Planned Flashcard Features

- Spaced repetition algorithm
- Customizable study sessions
- Progress tracking
- Card creation and editing

### Implementation Notes

- Create `src/flashcard_system.py` module
- Use session state for card state
- Implement spaced repetition logic
- Add card statistics

## 🧪 Testing

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest

# Run with coverage
pytest --cov=src
```

### Test Structure

```
tests/
├── __init__.py
├── test_data_loader.py
├── test_ui_components.py
├── test_theme_manager.py
└── test_integration.py
```

### Writing Tests

```python
import pytest
from src.data_loader import load_drugs_data, filter_drugs

def test_load_drugs_data():
    """Test drug data loading"""
    drugs = load_drugs_data()
    assert isinstance(drugs, list)
    assert len(drugs) > 0

def test_filter_drugs():
    """Test drug filtering"""
    drugs = load_drugs_data()
    filtered = filter_drugs(drugs, "P2", "Fall", "Pop")
    assert all(drug['year'] == 'P2' for drug in filtered)
```

## 🚀 Deployment

### Local Development

```bash
# Start development server
streamlit run app.py

# Start with specific port
streamlit run app.py --server.port 8501
```

### Production Deployment

1. **Prepare for deployment**:
   - Update `requirements.txt`
   - Configure `.streamlit/config.toml`
   - Test all features

2. **Deploy to cloud**:
   - Use Streamlit Cloud
   - Configure environment variables
   - Set up custom domain

## 🔧 Configuration

### Streamlit Configuration

Edit `.streamlit/config.toml`:

```toml
[global]
developmentMode = false

[server]
port = 8501
headless = false
enableCORS = false
enableXsrfProtection = false

[theme]
primaryColor = "#E5748F"
backgroundColor = "#000000"
secondaryBackgroundColor = "#1a1a1a"
textColor = "#FFFFFF"
```

### Environment Variables

Create `.env` file for sensitive data:

```env
# Database configuration
DATABASE_URL=your_database_url

# API keys
API_KEY=your_api_key

# Debug mode
DEBUG=false
```

## 📱 Mobile Development

### Responsive Design

- Use Streamlit's responsive features
- Test on different screen sizes
- Optimize for touch interfaces
- Consider mobile-specific interactions

### Mobile Testing

- Test on actual devices
- Use browser developer tools
- Check touch interactions
- Verify performance

## 🐛 Debugging

### Common Issues

1. **Import errors**: Check module paths
2. **Session state issues**: Clear browser cache
3. **Theme not applying**: Check CSS syntax
4. **Data loading errors**: Verify file paths

### Debug Tools

- Use `st.write()` for debugging
- Check Streamlit logs
- Use browser developer tools
- Enable debug mode

## 📈 Performance

### Optimization Tips

- Use `@st.cache_data` for expensive operations
- Minimize re-renders
- Optimize images and assets
- Use efficient data structures

### Monitoring

- Monitor memory usage
- Check response times
- Track user interactions
- Analyze performance metrics

## 🔒 Security

### Best Practices

- Validate all inputs
- Sanitize user data
- Use secure session management
- Implement proper error handling

### Security Checklist

- [ ] Input validation
- [ ] XSS prevention
- [ ] CSRF protection
- [ ] Secure data storage
- [ ] Error handling

---

**Happy Developing! 🎵💊📚**
