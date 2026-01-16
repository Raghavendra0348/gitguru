import json
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QRadioButton, QMessageBox, QFrame, QButtonGroup,
    QProgressBar
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class QuizPage(QWidget):
    def __init__(self, parent=None):
        super().__init__()
        self.parent_window = parent
        
        # Window styling
        self.setWindowTitle("GitGuru Quiz")
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                font-family: 'Ubuntu', 'Segoe UI', sans-serif;
            }
        """)

        with open("data/quizzes.json") as f:
            self.questions = json.load(f)

        self.current = 0
        self.score = 0

        # Main layout
        mainLayout = QVBoxLayout()
        mainLayout.setContentsMargins(40, 30, 40, 30)
        mainLayout.setSpacing(15)

        # Title with icon
        titleLabel = QLabel("🎯 GitGuru Quiz")
        titleLabel.setObjectName("pageTitle")
        titleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titleLabel.setStyleSheet("""
            color: #ffffff;
            font-size: 28px;
            font-weight: bold;
            padding: 10px;
        """)
        mainLayout.addWidget(titleLabel)

        # Progress bar
        self.progressBar = QProgressBar()
        self.progressBar.setMinimum(0)
        self.progressBar.setMaximum(len(self.questions))
        self.progressBar.setValue(0)
        self.progressBar.setTextVisible(False)
        self.progressBar.setFixedHeight(6)
        self.progressBar.setStyleSheet("""
            QProgressBar {
                border: none;
                border-radius: 3px;
                background-color: #2d2d2d;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #007acc, stop:1 #00a2ff);
                border-radius: 3px;
            }
        """)
        mainLayout.addWidget(self.progressBar)

        # Quiz card container
        self.cardFrame = QFrame()
        self.cardFrame.setObjectName("quizContainer")
        self.cardFrame.setStyleSheet("""
            #quizContainer {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #2d2d2d, stop:1 #252526);
                border-radius: 12px;
                border: 1px solid #3e3e42;
                padding: 25px;
            }
        """)
        
        cardLayout = QVBoxLayout()
        cardLayout.setSpacing(12)

        # Question number indicator
        self.questionNumber = QLabel()
        self.questionNumber.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.questionNumber.setStyleSheet("""
            color: #007acc;
            font-size: 12px;
            font-weight: bold;
            letter-spacing: 1px;
        """)
        cardLayout.addWidget(self.questionNumber)

        # Question text
        self.questionLabel = QLabel()
        self.questionLabel.setObjectName("questionLabel")
        self.questionLabel.setWordWrap(True)
        self.questionLabel.setMinimumHeight(60)
        self.questionLabel.setStyleSheet("""
            color: #ffffff;
            font-size: 18px;
            font-weight: bold;
            line-height: 1.5;
            padding: 10px 0;
        """)
        cardLayout.addWidget(self.questionLabel)

        # Separator
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setStyleSheet("background-color: #3e3e42;")
        separator.setFixedHeight(1)
        cardLayout.addWidget(separator)

        # Options label
        optionsLabel = QLabel("Choose your answer:")
        optionsLabel.setStyleSheet("""
            color: #888888;
            font-size: 12px;
            margin-top: 8px;
            letter-spacing: 0.5px;
        """)
        cardLayout.addWidget(optionsLabel)

        # Radio buttons with button group for mutual exclusivity
        self.buttonGroup = QButtonGroup()
        self.options = []

        for i in range(4):  # Support up to 4 options
            rb = QRadioButton()
            rb.setObjectName("quizOption")
            rb.setStyleSheet("""
                QRadioButton {
                    color: #d4d4d4;
                    font-size: 14px;
                    padding: 12px 15px;
                    spacing: 12px;
                    border-radius: 8px;
                    margin: 3px 0;
                }
                QRadioButton:hover {
                    background-color: #2a2d2e;
                }
                QRadioButton::indicator {
                    width: 18px;
                    height: 18px;
                    border-radius: 9px;
                    border: 2px solid #007acc;
                    background-color: #1e1e1e;
                }
                QRadioButton::indicator:checked {
                    background: qradialgradient(cx:0.5, cy:0.5, radius:0.4,
                        fx:0.5, fy:0.5, stop:0 #007acc, stop:1 #007acc);
                    border: 2px solid #007acc;
                }
                QRadioButton::indicator:hover {
                    border: 2px solid #1c8ad6;
                }
            """)
            self.options.append(rb)
            self.buttonGroup.addButton(rb)
            cardLayout.addWidget(rb)

        cardLayout.addSpacing(15)
        
        self.cardFrame.setLayout(cardLayout)
        mainLayout.addWidget(self.cardFrame)

        # Button layout
        btnLayout = QHBoxLayout()
        btnLayout.addStretch()
        
        self.nextBtn = QPushButton("Next Question →")
        self.nextBtn.setObjectName("navButton")
        self.nextBtn.setMinimumWidth(180)
        self.nextBtn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0e7fd0, stop:1 #007acc);
                color: white;
                padding: 14px 28px;
                border: none;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1c9be0, stop:1 #1c8ad6);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #005a9e, stop:1 #004a82);
            }
        """)
        self.nextBtn.clicked.connect(self.next_question)
        
        btnLayout.addWidget(self.nextBtn)
        mainLayout.addLayout(btnLayout)

        mainLayout.addStretch()
        self.setLayout(mainLayout)

        self.load_question()

    def load_question(self):
        """Load current question and options"""
        if self.current >= len(self.questions):
            return
            
        q = self.questions[self.current]
        
        # Update progress bar
        self.progressBar.setValue(self.current)
        
        # Update question number
        self.questionNumber.setText(f"QUESTION {self.current + 1} OF {len(self.questions)}")
        
        # Update question text
        self.questionLabel.setText(q["question"])
        
        # Update options - hide unused, show used
        num_options = len(q["options"])
        for i, rb in enumerate(self.options):
            if i < num_options:
                rb.setText(q["options"][i])
                rb.setChecked(False)
                rb.setVisible(True)
            else:
                rb.setVisible(False)
        
        # Update button text
        if self.current == len(self.questions) - 1:
            self.nextBtn.setText("Finish Quiz 🏁")
        else:
            self.nextBtn.setText("Next Question →")

    def next_question(self):
        """Handle next question or finish quiz"""
        # Check selected answer
        selected = None
        for rb in self.options:
            if rb.isChecked():
                selected = rb.text()
                break

        # Validate selection
        if selected is None:
            msgBox = QMessageBox(self)
            msgBox.setWindowTitle("No Answer Selected")
            msgBox.setText("Please select an answer before continuing.")
            msgBox.setIcon(QMessageBox.Icon.Warning)
            msgBox.setStyleSheet("""
                QMessageBox {
                    background-color: #252526;
                }
                QMessageBox QLabel {
                    color: #d4d4d4;
                    font-size: 14px;
                }
            """)
            msgBox.exec()
            return

        # Check if answer is correct
        if selected == self.questions[self.current]["answer"]:
            self.score += 1

        self.current += 1

        # Load next question or show results
        if self.current < len(self.questions):
            self.load_question()
        else:
            self.show_results()

    def show_results(self):
        """Display quiz results"""
        total = len(self.questions)
        percentage = (self.score / total) * 100
        
        # Determine grade and emoji
        if percentage >= 90:
            grade = "Outstanding! 🏆"
            grade_color = "#ffd700"
            message = "You're a Git master!"
        elif percentage >= 80:
            grade = "Excellent! 🌟"
            grade_color = "#28a745"
            message = "You've mastered this topic!"
        elif percentage >= 70:
            grade = "Good Job! 👍"
            grade_color = "#17a2b8"
            message = "You're on the right track!"
        elif percentage >= 60:
            grade = "Not Bad! 📖"
            grade_color = "#ffc107"
            message = "Review a few more lessons."
        else:
            grade = "Keep Learning! 📚"
            grade_color = "#dc3545"
            message = "Review the lessons and try again."
        
        result_text = f"""
        <div style='text-align: center; padding: 20px;'>
            <h2 style='color: {grade_color}; font-size: 24px; margin-bottom: 15px;'>{grade}</h2>
            <div style='background-color: #2d2d2d; border-radius: 10px; padding: 20px; margin: 15px 0;'>
                <p style='font-size: 16px; color: #888888; margin: 0;'>Your Score</p>
                <p style='font-size: 36px; color: {grade_color}; font-weight: bold; margin: 10px 0;'>
                    {self.score}/{total}
                </p>
                <p style='font-size: 18px; color: #d4d4d4;'>
                    {percentage:.0f}%
                </p>
            </div>
            <p style='font-size: 14px; color: #cccccc; margin-top: 15px;'>
                {message}
            </p>
        </div>
        """
        
        msgBox = QMessageBox(self)
        msgBox.setWindowTitle("Quiz Complete!")
        msgBox.setText(result_text)
        msgBox.setIcon(QMessageBox.Icon.Information)
        msgBox.setStandardButtons(QMessageBox.StandardButton.Ok)
        msgBox.setStyleSheet("""
            QMessageBox {
                background-color: #1e1e1e;
            }
            QMessageBox QLabel {
                color: #d4d4d4;
                min-width: 300px;
            }
            QMessageBox QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0e7fd0, stop:1 #007acc);
                color: white;
                padding: 10px 30px;
                border: none;
                border-radius: 6px;
                font-weight: bold;
                min-width: 100px;
            }
            QMessageBox QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1c9be0, stop:1 #1c8ad6);
            }
        """)
        msgBox.exec()
        
        # Record score in parent window
        if self.parent_window:
            self.parent_window.record_quiz_score(self.score, total)
        
        # Reset quiz
        self.current = 0
        self.score = 0
        self.load_question()
        
        # Close quiz window
        self.close()

