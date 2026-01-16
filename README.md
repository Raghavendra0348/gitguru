# GitGuru – Learn Git & GitHub

<div align="center">
  <h3>🚀 An Offline Learning Platform for Git & GitHub</h3>
  <p>Modern • Developer-Friendly • Ubuntu Desktop Application</p>
</div>

---

## 📖 Overview

**GitGuru** is a beautiful, modern desktop application designed to teach Git and GitHub from beginner to advanced levels. Built with PyQt6, it features a VS Code-inspired dark theme and an intuitive interface perfect for developers learning version control.

## ✨ Features

### 📚 Comprehensive Learning Modules
- **Git Modules**: Introduction, Installation, Basic Commands, Branching & Merging, Advanced Topics
- **GitHub Modules**: Introduction, Repositories, Push & Pull, Pull Requests, Collaboration

### 🎯 Interactive Quizzes
- Multiple-choice questions to test your knowledge
- Instant feedback with detailed results
- Score tracking and progress monitoring

### 📊 Progress Tracking
- Visual progress bars for module completion
- Statistics on lessons completed and quiz scores
- Track your learning journey

### 🎨 Modern UI/UX
- **Dark Theme**: VS Code and GitHub inspired design
- **Clean Layout**: Organized sidebar navigation with categorized sections
- **Developer-Friendly**: Syntax-highlighted code blocks
- **Responsive**: Smooth transitions and intuitive navigation

## 🖥️ Interface Components

### Sidebar Navigation
- **Git Modules Section**: 5 comprehensive lessons
- **GitHub Modules Section**: 5 collaboration-focused lessons
- **Other Section**: Quiz, Progress tracking, About page
- Active selection highlighting with blue accent (#007acc)

### Main Content Area
- Large, readable lesson title
- Formatted lesson content with code blocks
- Previous/Next navigation buttons
- "Start Quiz" button at module completion

### Quiz Interface
- Centered question cards
- Progress indicator (Question X of Y)
- Radio button options
- Detailed results with percentage and feedback

### Progress Dashboard
- Module completion progress bars
- Lessons completed counter
- Quiz statistics
- Visual performance tracking

## 🚀 Installation & Setup

### Prerequisites
```bash
# Python 3.8 or higher
python3 --version

# PyQt6
pip install PyQt6
```

### Running the Application
```bash
# Navigate to project directory
cd GitGuru

# Run the application
python3 main.py
```

## 📁 Project Structure

```
GitGuru/
├── main.py                 # Main application entry point
├── assets/
│   └── style.qss          # Qt stylesheet (dark theme)
├── data/
│   ├── lessons.json       # Lesson content
│   └── quizzes.json       # Quiz questions
├── ui/
│   └── quiz_page.py       # Quiz window component
└── README.md              # Documentation
```

## 🎨 Design Philosophy

### Color Palette
- **Primary Background**: `#1e1e1e` (Deep dark)
- **Sidebar Background**: `#252526` (Dark gray)
- **Text Color**: `#d4d4d4` (Light gray)
- **Accent Color**: `#007acc` (VS Code blue)
- **Code Block**: `#2d2d2d` (Darker gray)

### Typography
- **Primary Font**: Ubuntu, Segoe UI, sans-serif
- **Code Font**: Monospace
- **Sizes**: 14-28px (responsive hierarchy)

### UI Principles
- Minimal and clean
- High contrast for readability
- Consistent spacing and alignment
- Smooth transitions
- Accessible navigation

## 🎯 Target Users

- **Beginners**: Learning Git and version control for the first time
- **College Students**: Preparing for team projects and internships
- **Developers**: Brushing up on Git workflows and GitHub collaboration
- **Teams**: Training new members on version control best practices

## 🛠️ Technologies Used

- **Python 3.x**: Core programming language
- **PyQt6**: Modern Qt bindings for GUI
- **Qt Style Sheets**: Custom theming and styling
- **JSON**: Lightweight data storage

## 📚 Lesson Topics Covered

### Git Fundamentals
1. Introduction to Git
2. Installing Git on Ubuntu
3. Basic Commands (init, add, commit)
4. Branching & Merging strategies
5. Advanced features (stash, rebase, etc.)

### GitHub Collaboration
1. Introduction to GitHub platform
2. Creating and managing repositories
3. Push & Pull workflows
4. Pull Requests and code review
5. Team collaboration features

## 🎮 How to Use

1. **Launch the Application**: Run `python3 main.py`
2. **Navigate Lessons**: Click topics in the left sidebar
3. **Read and Learn**: Study the lesson content in the main area
4. **Take Quizzes**: Test your knowledge with interactive quizzes
5. **Track Progress**: Monitor your learning in the Progress section

## 🔮 Future Enhancements

- [ ] Add more advanced Git topics (rebase, cherry-pick, hooks)
- [ ] Interactive terminal for practicing Git commands
- [ ] Animated visualizations for Git workflows
- [ ] Bookmarking favorite lessons
- [ ] Export progress reports
- [ ] Multi-language support
- [ ] Lesson search functionality
- [ ] Code playground for hands-on practice

## 📝 License

This project is open-source and available for educational purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add more lesson content
- Improve UI/UX design
- Fix bugs or issues
- Suggest new features

## 💡 Credits

Designed and developed with ❤️ for the developer community.

Inspired by:
- Visual Studio Code
- GitHub's design language
- Modern Linux desktop applications

---

<div align="center">
  <p><strong>Happy Learning! 🚀</strong></p>
  <p>Master Git & GitHub with GitGuru</p>
</div>
