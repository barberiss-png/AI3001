# Contributing to AI 300 Pharmacy Study App

Thank you for your interest in contributing to the AI 300 Pharmacy Study App! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- A GitHub account

### Setup Development Environment

1. **Fork the repository** on GitHub
2. **Clone your fork:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/ai300-pharmacy-app.git
   cd ai300-pharmacy-app
   ```

3. **Create a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## 🏗️ Project Structure

```
ai300-pharmacy-app/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .streamlit/           # Streamlit configuration
│   └── config.toml
├── src/                  # Source code modules
│   ├── __init__.py
│   ├── data_loader.py    # Data loading functions
│   ├── ui_components.py  # UI components
│   └── theme_manager.py  # Theme management
├── data/                 # Data files
│   └── sample_drugs.json
├── tests/                # Test files
│   └── __init__.py
├── .gitignore
├── CONTRIBUTING.md
└── README.md
```

## 🌿 Branching Strategy

We use a feature branch workflow:

- **main**: Production-ready code
- **develop**: Integration branch for features
- **feature/**: Feature branches (e.g., `feature/quiz-system`)
- **bugfix/**: Bug fix branches (e.g., `bugfix/audio-player`)
- **hotfix/**: Critical fixes (e.g., `hotfix/security-patch`)

### Creating a Feature Branch

```bash
# Make sure you're on the main branch
git checkout main
git pull origin main

# Create and switch to a new feature branch
git checkout -b feature/your-feature-name

# Make your changes and commit
git add .
git commit -m "Add: your feature description"

# Push to your fork
git push origin feature/your-feature-name
```

## 📝 Development Guidelines

### Code Style
- Follow PEP 8 Python style guide
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions small and focused

### Commit Messages
Use clear, descriptive commit messages:
- `Add: new feature description`
- `Fix: bug description`
- `Update: what was updated`
- `Remove: what was removed`
- `Refactor: what was refactored`

### Testing
- Add tests for new features
- Ensure all tests pass before submitting PR
- Test the application manually after changes

## 🎯 Areas for Contribution

### High Priority
- **🎵 Audio System**: Implement real audio playback
- **📚 Data Management**: Build comprehensive drug database
- **🎯 Quiz Engine**: Create interactive quiz system
- **🃏 Flashcard System**: Implement spaced repetition

### Medium Priority
- **📱 Mobile UI**: Optimize for mobile devices
- **🎨 UI/UX**: Enhance visual design and user experience
- **🧪 Testing**: Add comprehensive test coverage
- **📖 Documentation**: Improve documentation and tutorials

### Low Priority
- **🔧 Performance**: Optimize app performance
- **🌐 Internationalization**: Add multi-language support
- **📊 Analytics**: Add usage analytics
- **🔐 Authentication**: Add user accounts

## 🚀 Submitting Changes

### Pull Request Process

1. **Create a Pull Request** from your feature branch
2. **Fill out the PR template** with:
   - Description of changes
   - Screenshots (if applicable)
   - Testing instructions
   - Any breaking changes

3. **Request review** from project maintainers
4. **Address feedback** and make requested changes
5. **Wait for approval** before merging

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Manual testing completed
- [ ] Unit tests added/updated
- [ ] All tests pass

## Screenshots
(If applicable, add screenshots)

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
```

## 🐛 Reporting Issues

When reporting issues, please include:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Screenshots (if applicable)
- System information (OS, Python version, etc.)

## 💡 Suggesting Features

For feature suggestions:
- Check existing issues first
- Provide clear description
- Explain the use case
- Consider implementation complexity

## 📞 Getting Help

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and general discussion
- **Email**: Contact project maintainers directly

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Happy Contributing! 🎵💊📚**
