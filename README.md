# 🎵 AI 300 - Pharmacy Study App

A collaborative Streamlit application that helps pharmacy students learn the top 300 drugs through music and interactive study modes.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Git

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/ai300-pharmacy-app.git
cd ai300-pharmacy-app
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run the application:**
```bash
# Windows (using batch file):
run_app.bat

# Or directly:
streamlit run app.py --server.headless true
```

5. **Open your browser:**
Navigate to `http://localhost:8501`

## 🎯 Features

### Current Features
- **🎨 Beautiful UI**: Pink gradient design matching original HTML mockup
- **🔍 Interactive Filters**: Filter drugs by pharmacy year, semester, and music genre
- **📊 Study Statistics**: Track progress with songs played, drugs studied, completion rate, and study time
- **🎵 Now Playing**: View current drug information with simulated audio player
- **📝 Lyrics Display**: Formatted lyrics with highlighted drug names and key information
- **🎓 Study Modes**: Quiz mode and flashcards (UI ready for implementation)

### Planned Features
- **🎵 Audio Integration**: Real audio playback for drug songs
- **📚 Database Integration**: Comprehensive drug database
- **🎯 Quiz System**: Interactive fill-in-the-blank quizzes
- **🃏 Flashcard System**: Spaced repetition learning
- **👤 User Progress**: Individual progress tracking
- **📱 Mobile Responsive**: Optimized for mobile devices

## 🏗️ Project Structure

```
ai300-pharmacy-app/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── run_app.bat           # Windows launcher script
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── data/                 # Data files (to be added)
│   ├── drugs.json        # Drug database
│   └── lyrics/           # Lyrics files
├── src/                  # Source code modules (to be added)
│   ├── __init__.py
│   ├── data_loader.py    # Data loading functions
│   ├── audio_player.py   # Audio functionality
│   └── quiz_system.py    # Quiz logic
└── tests/                # Test files (to be added)
    ├── __init__.py
    └── test_app.py
```

## 🤝 Contributing

### Development Workflow

1. **Fork the repository** on GitHub
2. **Clone your fork:**
```bash
git clone https://github.com/yourusername/ai300-pharmacy-app.git
cd ai300-pharmacy-app
```

3. **Create a feature branch:**
```bash
git checkout -b feature/your-feature-name
```

4. **Make your changes** and test them:
```bash
streamlit run app.py --server.headless true
```

5. **Commit your changes:**
```bash
git add .
git commit -m "Add: your feature description"
```

6. **Push to your fork:**
```bash
git push origin feature/your-feature-name
```

7. **Create a Pull Request** on GitHub

### Development Guidelines

- **Code Style**: Follow PEP 8 Python style guide
- **Documentation**: Add docstrings to new functions
- **Testing**: Add tests for new features
- **Commits**: Use clear, descriptive commit messages
- **Branches**: Use feature branches for new work

### Collaboration Areas

- **🎵 Audio System**: Implement real audio playback
- **📚 Data Management**: Build comprehensive drug database
- **🎯 Quiz Engine**: Create interactive quiz system
- **🃏 Flashcard System**: Implement spaced repetition
- **📱 Mobile UI**: Optimize for mobile devices
- **🎨 UI/UX**: Enhance visual design and user experience
- **🧪 Testing**: Add comprehensive test coverage
- **📖 Documentation**: Improve documentation and tutorials

## 🛠️ Technical Stack

- **Frontend**: Streamlit, HTML/CSS
- **Backend**: Python
- **Data**: JSON, CSV (planned: SQLite/PostgreSQL)
- **Audio**: (Planned: PyAudio, pygame)
- **Testing**: (Planned: pytest)

## 📋 Development Roadmap

### Phase 1: Core Features ✅
- [x] Basic UI with original design
- [x] Filter system
- [x] Statistics display
- [x] Lyrics display
- [x] Study mode placeholders

### Phase 2: Data & Audio 🚧
- [ ] Drug database integration
- [ ] Audio playback system
- [ ] Real lyrics integration
- [ ] Progress tracking

### Phase 3: Interactive Learning 🎯
- [ ] Quiz system implementation
- [ ] Flashcard system
- [ ] User authentication
- [ ] Progress analytics

### Phase 4: Advanced Features 📱
- [ ] Mobile optimization
- [ ] Offline mode
- [ ] Advanced analytics
- [ ] Social features

## 🐛 Bug Reports & Feature Requests

Please use GitHub Issues to report bugs or request features. Include:
- Clear description of the issue/request
- Steps to reproduce (for bugs)
- Expected vs actual behavior
- Screenshots if applicable

## 📄 License

This project is open source and available under the MIT License.

## 👥 Contributors

- **Sophia Barberis** - Project Creator & Lead Developer
- **Natalie Ayala Yglesias** - Project Creator & Lead Developer

## 🙏 Acknowledgments

- Pharmacy students and educators for feedback
- Open source community for tools and libraries
- Music and education communities for inspiration

---

**Happy Learning! 🎵💊📚**
