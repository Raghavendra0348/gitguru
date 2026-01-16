import sys, json, os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QListWidget, QListWidgetItem,
    QTextEdit, QTextBrowser, QHBoxLayout, QWidget, QPushButton, QVBoxLayout,
    QLabel, QFrame, QScrollArea, QProgressBar, QStackedWidget
)
from PyQt6.QtCore import Qt, QSize, QUrl
from PyQt6.QtGui import QFont, QIcon, QTextDocument
from ui.quiz_page import QuizPage

class GitGuru(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GitGuru – Learn Git & GitHub")
        self.setGeometry(100, 100, 1200, 700)
        self.setMinimumSize(1000, 600)

        # Load lessons
        with open("data/lessons.json") as f:
            self.lessons = json.load(f)

        # Track progress
        self.completed_lessons = set()
        self.quiz_scores = []

        # Main container
        mainWidget = QWidget()
        mainLayout = QHBoxLayout()
        mainLayout.setContentsMargins(0, 0, 0, 0)
        mainLayout.setSpacing(0)

        # Create sidebar
        self.sidebar = self.create_sidebar()
        
        # Create stacked widget for different pages
        self.stackedWidget = QStackedWidget()
        
        # Create pages
        self.lessonPage = self.create_lesson_page()
        self.progressPage = self.create_progress_page()
        self.aboutPage = self.create_about_page()
        
        self.stackedWidget.addWidget(self.lessonPage)
        self.stackedWidget.addWidget(self.progressPage)
        self.stackedWidget.addWidget(self.aboutPage)

        # Add to main layout
        mainLayout.addWidget(self.sidebar)
        mainLayout.addWidget(self.stackedWidget)
        
        mainWidget.setLayout(mainLayout)
        self.setCentralWidget(mainWidget)

        # Display first lesson
        self.display_lesson(0)

    def create_sidebar(self):
        """Create the left sidebar with navigation"""
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(280)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Logo/Header
        header = QLabel("GitGuru")
        header.setObjectName("logo")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setFixedHeight(80)
        layout.addWidget(header)

        # Separator
        separator1 = QFrame()
        separator1.setObjectName("separator")
        separator1.setFixedHeight(1)
        layout.addWidget(separator1)

        # Navigation List
        self.navList = QListWidget()
        self.navList.setObjectName("navList")
        self.navList.setSpacing(2)
        
        # Git Modules Section
        self.add_section_header("📚 GIT MODULES")
        git_topics = [
            "Introduction to Git",
            "Installing Git",
            "Git Workflow - Three States",
            "git init & status",
            "git add",
            "git commit",
            "Branching & Merging",
            "Resolving Merge Conflicts",
            "Advanced Git - Stash & Reset",
            "Git Log & History"
        ]
        
        for topic in git_topics:
            item = QListWidgetItem(f"  {topic}")
            item.setData(Qt.ItemDataRole.UserRole, "lesson")
            self.navList.addItem(item)

        # GitHub Modules Section
        self.add_section_header("🌐 GITHUB MODULES")
        github_topics = [
            "Introduction to GitHub",
            "Creating Repositories",
            "Push & Pull",
            "Pull Requests",
            "Collaboration"
        ]
        
        for topic in github_topics:
            item = QListWidgetItem(f"  {topic}")
            item.setData(Qt.ItemDataRole.UserRole, "lesson")
            self.navList.addItem(item)

        # Other Section
        self.add_section_header("⚙️ OTHER")
        other_items = [
            ("  📝 Quiz", "quiz"),
            ("  📊 Progress", "progress"),
            ("  ℹ️  About", "about")
        ]
        
        for text, action in other_items:
            item = QListWidgetItem(text)
            item.setData(Qt.ItemDataRole.UserRole, action)
            self.navList.addItem(item)

        self.navList.currentRowChanged.connect(self.on_nav_changed)
        layout.addWidget(self.navList)

        sidebar.setLayout(layout)
        return sidebar

    def add_section_header(self, text):
        """Add a section header to navigation"""
        item = QListWidgetItem(text)
        item.setFlags(Qt.ItemFlag.NoItemFlags)  # Make it non-selectable
        item.setData(Qt.ItemDataRole.UserRole, "header")
        font = QFont()
        font.setBold(True)
        font.setPointSize(9)
        item.setFont(font)
        self.navList.addItem(item)

    def create_lesson_page(self):
        """Create the main lesson content page"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)

        # Header bar
        headerBar = QFrame()
        headerBar.setObjectName("headerBar")
        headerBar.setFixedHeight(70)
        
        headerLayout = QVBoxLayout()
        headerLayout.setContentsMargins(30, 15, 30, 15)
        
        self.lessonTitle = QLabel("Welcome to GitGuru")
        self.lessonTitle.setObjectName("lessonTitle")
        headerLayout.addWidget(self.lessonTitle)
        
        headerBar.setLayout(headerLayout)
        layout.addWidget(headerBar)

        # Content area with scroll
        contentWidget = QWidget()
        contentLayout = QVBoxLayout()
        contentLayout.setContentsMargins(30, 20, 30, 20)
        
        self.textArea = QTextBrowser()
        self.textArea.setObjectName("contentArea")
        self.textArea.setReadOnly(True)
        self.textArea.setOpenExternalLinks(False)
        self.textArea.setOpenLinks(False)
        contentLayout.addWidget(self.textArea)

        # Navigation buttons
        btnLayout = QHBoxLayout()
        btnLayout.addStretch()
        
        self.prevBtn = QPushButton("← Previous")
        self.prevBtn.setObjectName("navButton")
        self.prevBtn.clicked.connect(self.prev_lesson)
        
        self.nextBtn = QPushButton("Next →")
        self.nextBtn.setObjectName("navButton")
        self.nextBtn.clicked.connect(self.next_lesson)
        
        self.quizBtn = QPushButton("🎯 Start Quiz")
        self.quizBtn.setObjectName("quizButton")
        self.quizBtn.clicked.connect(self.open_quiz)
        
        btnLayout.addWidget(self.prevBtn)
        btnLayout.addWidget(self.nextBtn)
        btnLayout.addWidget(self.quizBtn)
        
        contentLayout.addLayout(btnLayout)
        contentWidget.setLayout(contentLayout)
        
        layout.addWidget(contentWidget)
        page.setLayout(layout)
        return page

    def create_progress_page(self):
        """Create the progress tracking page"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # Title
        title = QLabel("📊 Your Learning Progress")
        title.setObjectName("pageTitle")
        layout.addWidget(title)

        # Git Module Progress
        gitLabel = QLabel("Git Modules Completion")
        gitLabel.setObjectName("progressLabel")
        layout.addWidget(gitLabel)
        
        self.gitProgress = QProgressBar()
        self.gitProgress.setObjectName("progressBar")
        self.gitProgress.setValue(0)
        self.gitProgress.setTextVisible(True)
        layout.addWidget(self.gitProgress)

        # GitHub Module Progress
        githubLabel = QLabel("GitHub Modules Completion")
        githubLabel.setObjectName("progressLabel")
        layout.addWidget(githubLabel)
        
        self.githubProgress = QProgressBar()
        self.githubProgress.setObjectName("progressBar")
        self.githubProgress.setValue(0)
        self.githubProgress.setTextVisible(True)
        layout.addWidget(self.githubProgress)

        # Stats
        self.statsLabel = QLabel()
        self.statsLabel.setObjectName("statsLabel")
        self.update_stats()
        layout.addWidget(self.statsLabel)

        layout.addStretch()
        page.setLayout(layout)
        return page

    def create_about_page(self):
        """Create the about page"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(15)

        title = QLabel("ℹ️  About GitGuru")
        title.setObjectName("pageTitle")
        layout.addWidget(title)

        about_text = """
        <h2>GitGuru – Learn Git & GitHub</h2>
        <p style='font-size: 14px; color: #d4d4d4; line-height: 1.6;'>
        GitGuru is an offline learning platform designed to help developers master Git and GitHub 
        from beginner to advanced levels.
        </p>
        
        <h3>Features:</h3>
        <ul style='font-size: 14px; color: #d4d4d4; line-height: 1.8;'>
            <li>Comprehensive Git tutorials</li>
            <li>GitHub collaboration guides</li>
            <li>Interactive quizzes</li>
            <li>Progress tracking</li>
            <li>Developer-friendly dark theme</li>
        </ul>
        
        <h3>Target Users:</h3>
        <p style='font-size: 14px; color: #d4d4d4;'>
        Beginners learning Git • College students • Developers preparing for teamwork
        </p>
        
        <p style='font-size: 12px; color: #888; margin-top: 30px;'>
        Version 1.0.0 | Made for Ubuntu Desktop
        </p>
        """
        
        aboutContent = QLabel(about_text)
        aboutContent.setObjectName("aboutContent")
        aboutContent.setWordWrap(True)
        aboutContent.setTextFormat(Qt.TextFormat.RichText)
        layout.addWidget(aboutContent)

        layout.addStretch()
        page.setLayout(layout)
        return page

    def on_nav_changed(self, index):
        """Handle navigation item selection"""
        if index < 0:
            return
            
        item = self.navList.item(index)
        action = item.data(Qt.ItemDataRole.UserRole)
        
        if action == "header":
            return
        elif action == "lesson":
            self.stackedWidget.setCurrentWidget(self.lessonPage)
            # Map to actual lesson index (skip headers)
            lesson_index = self.get_lesson_index(index)
            if lesson_index >= 0:
                self.display_lesson(lesson_index)
        elif action == "quiz":
            self.stackedWidget.setCurrentWidget(self.lessonPage)
            self.open_quiz()
        elif action == "progress":
            self.update_progress()
            self.stackedWidget.setCurrentWidget(self.progressPage)
        elif action == "about":
            self.stackedWidget.setCurrentWidget(self.aboutPage)

    def get_lesson_index(self, nav_index):
        """Convert navigation index to lesson index"""
        lesson_count = 0
        for i in range(nav_index + 1):
            item = self.navList.item(i)
            if item and item.data(Qt.ItemDataRole.UserRole) == "lesson":
                lesson_count += 1
        
        return min(lesson_count - 1, len(self.lessons) - 1)

    def display_lesson(self, index):
        """Display a lesson in the content area"""
        if 0 <= index < len(self.lessons):
            self.current_lesson = index
            lesson = self.lessons[index]
            
            self.lessonTitle.setText(lesson["title"])
            
            # Format content with code blocks
            content = lesson["content"]
            formatted_content = self.format_lesson_content(content)
            self.textArea.setHtml(formatted_content)
            
            # Update navigation buttons
            self.prevBtn.setEnabled(index > 0)
            self.nextBtn.setEnabled(index < len(self.lessons) - 1)
            
            # Mark as completed
            self.completed_lessons.add(index)

    def format_lesson_content(self, content):
        """Format lesson content with professional styling - diagrams, code blocks, tips, etc."""
        import re
        
        # CSS styles for different elements
        base_style = """
        <style>
            body { 
                font-family: 'Ubuntu', 'Segoe UI', sans-serif; 
                color: #d4d4d4; 
                line-height: 1.8;
                font-size: 15px;
            }
            .header {
                color: #4fc3f7;
                font-size: 22px;
                font-weight: bold;
                margin: 25px 0 15px 0;
                padding-bottom: 8px;
                border-bottom: 2px solid #007acc;
            }
            .subheader {
                color: #81d4fa;
                font-size: 17px;
                font-weight: bold;
                margin: 20px 0 10px 0;
            }
            .highlight {
                color: #4fc3f7;
                font-weight: bold;
            }
            .bold {
                color: #ffffff;
                font-weight: bold;
            }
            .code-block {
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                border-left: 4px solid #007acc;
                border-radius: 6px;
                padding: 14px 18px;
                margin: 12px 0;
                font-family: 'Ubuntu Mono', 'Consolas', 'Courier New', monospace;
                font-size: 14px;
                color: #4ec9b0;
                overflow-x: auto;
                white-space: pre;
            }
            .code-inline {
                background-color: #2d2d3d;
                color: #4ec9b0;
                padding: 2px 8px;
                border-radius: 4px;
                font-family: 'Ubuntu Mono', 'Consolas', monospace;
                font-size: 14px;
            }
            .output-block {
                background: linear-gradient(135deg, #1e3a1e 0%, #2d3d2d 100%);
                border-left: 4px solid #28a745;
                border-radius: 6px;
                padding: 12px 16px;
                margin: 8px 0;
                font-family: 'Ubuntu Mono', 'Consolas', monospace;
                font-size: 13px;
                color: #98c379;
                white-space: pre;
            }
            .diagram {
                background: linear-gradient(135deg, #1a1a2e 0%, #0f1419 100%);
                border: 1px solid #3e3e52;
                border-radius: 10px;
                padding: 16px 20px;
                margin: 18px 0;
                font-family: 'Ubuntu Mono', 'Consolas', 'Courier New', monospace;
                font-size: 12px;
                color: #b8c4ce;
                white-space: pre;
                overflow-x: auto;
                line-height: 1.4;
            }
            .tip {
                background: linear-gradient(135deg, #1a3a5c 0%, #0d2137 100%);
                border-left: 4px solid #17a2b8;
                border-radius: 6px;
                padding: 14px 18px;
                margin: 15px 0;
                color: #87ceeb;
            }
            .tip::before {
                content: '💡 TIP: ';
                font-weight: bold;
                color: #17a2b8;
            }
            .warning {
                background: linear-gradient(135deg, #4a3728 0%, #3d2b1f 100%);
                border-left: 4px solid #f0ad4e;
                border-radius: 6px;
                padding: 14px 18px;
                margin: 15px 0;
                color: #ffc107;
            }
            .warning::before {
                content: '⚠️ WARNING: ';
                font-weight: bold;
                color: #f0ad4e;
            }
            .info {
                background: linear-gradient(135deg, #2a2a4a 0%, #1f1f3a 100%);
                border-left: 4px solid #6c5ce7;
                border-radius: 6px;
                padding: 14px 18px;
                margin: 15px 0;
                color: #a29bfe;
            }
            .info::before {
                content: 'ℹ️ INFO: ';
                font-weight: bold;
                color: #6c5ce7;
            }
            .list {
                margin: 10px 0;
                padding-left: 10px;
            }
            .list-item {
                margin: 8px 0;
                padding-left: 8px;
            }
            .image-container {
                margin: 20px 0;
                text-align: center;
                background: #252526;
                border-radius: 12px;
                padding: 15px;
                border: 1px solid #3e3e42;
            }
            .image-container img {
                max-width: 100%;
                height: auto;
                border-radius: 8px;
            }
            .table-container {
                margin: 15px 0;
                background: #252526;
                border-radius: 8px;
                overflow: hidden;
                border: 1px solid #3e3e42;
            }
            table {
                width: 100%;
                border-collapse: collapse;
                font-size: 14px;
            }
            th {
                background: linear-gradient(135deg, #007acc 0%, #005a9e 100%);
                color: white;
                padding: 12px 15px;
                text-align: left;
                font-weight: bold;
                border-bottom: 2px solid #005a9e;
            }
            td {
                padding: 10px 15px;
                border-bottom: 1px solid #3e3e42;
                color: #d4d4d4;
            }
            tr:nth-child(even) td {
                background-color: #2a2a2a;
            }
            tr:hover td {
                background-color: #094771;
            }
            p {
                margin: 8px 0;
            }
        </style>
        """
        
        html = base_style + "<div style='padding: 5px;'>"
        
        # Process custom tags
        # Headers
        content = re.sub(r'§HEADER§(.*?)§/HEADER§', r'<div class="header">\1</div>', content)
        content = re.sub(r'§SUBHEADER§(.*?)§/SUBHEADER§', r'<div class="subheader">\1</div>', content)
        
        # Highlights and bold
        content = re.sub(r'§HIGHLIGHT§(.*?)§/HIGHLIGHT§', r'<span class="highlight">\1</span>', content)
        content = re.sub(r'§BOLD§(.*?)§/BOLD§', r'<span class="bold">\1</span>', content)
        
        # Code blocks (multiline)
        content = re.sub(r'§CODE§(.*?)§/CODE§', r'<div class="code-block">\1</div>', content, flags=re.DOTALL)
        content = re.sub(r'§CODE_INLINE§(.*?)§/CODE_INLINE§', r'<span class="code-inline">\1</span>', content)
        
        # Output blocks
        content = re.sub(r'§OUTPUT§(.*?)§/OUTPUT§', r'<div class="output-block">\1</div>', content, flags=re.DOTALL)
        
        # Diagrams
        content = re.sub(r'§DIAGRAM§(.*?)§/DIAGRAM§', r'<div class="diagram">\1</div>', content, flags=re.DOTALL)
        
        # Images - convert SVG paths to HTML img tags
        def process_image(match):
            image_path = match.group(1).strip()
            # Get absolute path relative to the application directory
            if not os.path.isabs(image_path):
                # Get the directory where main.py is located
                base_dir = os.path.dirname(os.path.abspath(__file__))
                abs_path = os.path.join(base_dir, image_path)
            else:
                abs_path = image_path
            
            # Convert to QUrl format for Qt
            file_url = QUrl.fromLocalFile(abs_path).toString()
            return f'<div class="image-container"><img src="{file_url}" width="700" alt="Diagram" /></div>'
        
        content = re.sub(r'§IMAGE§(.*?)§/IMAGE§', process_image, content)
        
        # Tables
        def process_table(match):
            table_content = match.group(1).strip()
            lines = table_content.split('\n')
            html_table = '<div class="table-container"><table>'
            
            for i, line in enumerate(lines):
                line = line.strip()
                if not line:
                    continue
                cells = [cell.strip() for cell in line.split('|')]
                if i == 0:
                    # Header row
                    html_table += '<thead><tr>'
                    for cell in cells:
                        html_table += f'<th>{cell}</th>'
                    html_table += '</tr></thead><tbody>'
                else:
                    # Data rows
                    html_table += '<tr>'
                    for cell in cells:
                        html_table += f'<td>{cell}</td>'
                    html_table += '</tr>'
            
            html_table += '</tbody></table></div>'
            return html_table
        
        content = re.sub(r'§TABLE§(.*?)§/TABLE§', process_table, content, flags=re.DOTALL)
        
        # Tips, warnings, info boxes
        content = re.sub(r'§TIP§(.*?)§/TIP§', r'<div class="tip">\1</div>', content)
        content = re.sub(r'§WARNING§(.*?)§/WARNING§', r'<div class="warning">\1</div>', content)
        content = re.sub(r'§INFO§(.*?)§/INFO§', r'<div class="info">\1</div>', content)
        
        # Lists
        def process_list(match):
            list_content = match.group(1)
            items = list_content.strip().split('\n')
            html_list = '<div class="list">'
            for item in items:
                item = item.strip()
                if item.startswith('•'):
                    item = item[1:].strip()
                    html_list += f'<div class="list-item">• {item}</div>'
            html_list += '</div>'
            return html_list
        
        content = re.sub(r'§LIST§(.*?)§/LIST§', process_list, content, flags=re.DOTALL)
        
        # Convert remaining newlines to proper spacing
        lines = content.split('\n')
        processed_lines = []
        for line in lines:
            line = line.strip()
            if line and not line.startswith('<'):
                processed_lines.append(f'<p>{line}</p>')
            else:
                processed_lines.append(line)
        
        content = '\n'.join(processed_lines)
        
        # Handle legacy code detection for backwards compatibility
        lines = content.split('\n')
        final_content = []
        for line in lines:
            # Check if it's a git or sudo command not already in a code block
            if ('git ' in line or 'sudo ' in line or 'mkdir ' in line or 'cd ' in line) and '<div class="code-block">' not in line and '<p>' in line:
                # Extract command from paragraph
                command = re.sub(r'<p>(.*?)</p>', r'\1', line)
                if command.strip().startswith(('git ', 'sudo ', 'mkdir ', 'cd ')):
                    final_content.append(f'<div class="code-block">{command.strip()}</div>')
                else:
                    final_content.append(line)
            else:
                final_content.append(line)
        
        html += '\n'.join(final_content)
        html += "</div>"
        
        return html

    def prev_lesson(self):
        """Go to previous lesson"""
        if self.current_lesson > 0:
            self.display_lesson(self.current_lesson - 1)

    def next_lesson(self):
        """Go to next lesson"""
        if self.current_lesson < len(self.lessons) - 1:
            self.display_lesson(self.current_lesson + 1)

    def update_progress(self):
        """Update progress bars and stats"""
        total_lessons = len(self.lessons)
        completed = len(self.completed_lessons)
        
        if total_lessons > 0:
            progress_percent = int((completed / total_lessons) * 100)
            self.gitProgress.setValue(progress_percent)
            self.githubProgress.setValue(progress_percent // 2)  # Simulated
        
        self.update_stats()

    def update_stats(self):
        """Update statistics display"""
        stats_html = f"""
        <div style='background-color: #2d2d2d; padding: 20px; border-radius: 8px; margin-top: 20px;'>
            <h3 style='color: #007acc;'>Statistics</h3>
            <p style='font-size: 16px; color: #d4d4d4;'>
                ✅ Lessons Completed: <b>{len(self.completed_lessons)}/{len(self.lessons)}</b><br>
                🎯 Quizzes Taken: <b>{len(self.quiz_scores)}</b><br>
                📈 Average Quiz Score: <b>{sum(self.quiz_scores)/len(self.quiz_scores) if self.quiz_scores else 0:.1f}%</b>
            </p>
        </div>
        """
        self.statsLabel.setText(stats_html)

    def open_quiz(self):
        """Open quiz window"""
        self.quizWindow = QuizPage(self)
        self.quizWindow.setWindowTitle("GitGuru Quiz")
        self.quizWindow.resize(600, 400)
        self.quizWindow.show()

    def record_quiz_score(self, score, total):
        """Record quiz score for progress tracking"""
        percentage = (score / total) * 100 if total > 0 else 0
        self.quiz_scores.append(percentage)


# ---------- App Start ----------
app = QApplication(sys.argv)

# Load stylesheet
with open("assets/style.qss") as f:
    app.setStyleSheet(f.read())

window = GitGuru()
window.show()
sys.exit(app.exec())
