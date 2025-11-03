# dashboard.py
import os
import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QStackedWidget, QCalendarWidget, QProgressBar, QFrame, QFormLayout, QLineEdit,
    QScrollArea
)
from PySide6.QtGui import QFont, QPixmap, QIcon
from PySide6.QtCore import Qt, QSize
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

ASSETS_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), os.pardir, "assets"))

# ✅ Helper to load JPEG/JPG/PNG automatically
def load_image(name):
    """Looks for an image in assets/ with .jpg, .jpeg, or .png extension."""
    for ext in ["jpg", "jpeg", "png"]:
        path = os.path.join(ASSETS_DIR, f"{name}.{ext}")
        if os.path.exists(path):
            pix = QPixmap(path)
            if not pix.isNull():
                return pix
    return None


class ChartCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=2.6, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        self.setParent(parent)
        self.plot()

    def plot(self):
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        hours = [4, 5, 3, 7, 2, 8, 5]
        self.axes.clear()
        self.axes.bar(days, hours, color="#4CAF50")
        self.axes.set_title("Weekly Study Hours")
        self.draw()


class Dashboard(QWidget):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.setWindowTitle(f"{self.username} — Student DBMS")
        self.setGeometry(150, 80, 1200, 760)
        self.setStyleSheet("""
            QWidget { background-color: #F6F8FA; font-family: Arial; color: #222; }
            QLabel { color: #222; }
        """)
        self._build_ui()

    def _build_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        sidebar_widget = QWidget()
        sidebar_widget.setFixedWidth(260)
        sidebar_widget.setStyleSheet("background-color: #F7FAFF;")
        sidebar_layout = QVBoxLayout(sidebar_widget)
        sidebar_layout.setContentsMargins(18, 18, 18, 18)
        sidebar_layout.setSpacing(12)

        # Logo
        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignCenter)
        logo_path = os.path.join(ASSETS_DIR, "logo.png")
        if os.path.exists(logo_path):
            pix = QPixmap(logo_path)
            if not pix.isNull():
                logo_label.setPixmap(pix.scaled(88, 88, Qt.KeepAspectRatio, Qt.SmoothTransformation))
            else:
                logo_label.setText("SDMS")
                logo_label.setFont(QFont("Arial", 20, QFont.Bold))
        else:
            logo_label.setText("SDMS")
            logo_label.setFont(QFont("Arial", 20, QFont.Bold))
        sidebar_layout.addWidget(logo_label)

        title = QLabel("Student DBMS")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(title)
        sidebar_layout.addSpacing(6)

        btn_style = """
            QPushButton {
                text-align: left;
                padding-left: 14px;
                font-size: 14px;
                background-color: #FFFFFF;
                border: 1px solid #E6E9EE;
                border-radius: 6px;
                color: #333;
                height: 42px;
            }
            QPushButton:hover {
                background-color: #EEF6FF;
                color: #0B63D6;
            }
            QPushButton:pressed {
                background-color: #E0EDFF;
            }
        """

        self.buttons = []
        pages = [
            ("Dashboard", self._create_dashboard_page),
            ("My Courses", self._create_courses_page),
            ("Marks", self._create_marks_page),
            ("Messages", self._create_messages_page),
            ("Notifications", self._create_notifications_page),
            ("Calendar", self._create_calendar_page),
            ("Settings", self._create_settings_page),
        ]

        self.stacked = QStackedWidget()

        # ✅ Sidebar buttons with icons beside text
        for i, (label_text, page_func) in enumerate(pages):
            btn = QPushButton(label_text)
            btn.setStyleSheet(btn_style)
            btn.setFont(QFont("Arial", 11))

            key = label_text.lower().replace(" ", "_")
            key_map = {
                "my_courses": "courses",
                "notifications": "notifications",
                "messages": "messages",
                "dashboard": "dashboard",
                "marks": "marks",
                "calendar": "calendar",
                "settings": "settings"
            }
            filename_key = key_map.get(key, key)

            pix = load_image(filename_key)
            if pix:
                icon = QIcon(pix)
                btn.setIcon(icon)
                btn.setIconSize(QSize(26, 26))  # same height as button
                btn.setStyleSheet(btn.styleSheet() + " QPushButton { padding-left: 8px; }")

            btn.clicked.connect(lambda checked, idx=i: self.switch_page(idx))
            sidebar_layout.addWidget(btn)
            self.buttons.append(btn)

        sidebar_layout.addStretch()
        main_layout.addWidget(sidebar_widget)

        # Content area
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(24, 20, 24, 20)
        content_layout.setSpacing(14)

        header = QLabel(f"Welcome — {self.username}")
        header.setFont(QFont("Arial", 18, QFont.Bold))
        content_layout.addWidget(header)

        for _, page_func in pages:
            page_widget = page_func()
            scroll = QScrollArea()
            scroll.setWidgetResizable(True)
            scroll.setFrameShape(QFrame.NoFrame)
            scroll.setWidget(page_widget)
            self.stacked.addWidget(scroll)

        content_layout.addWidget(self.stacked)
        main_layout.addWidget(content_widget, 1)
        self.switch_page(0)

    # ---------- Page creators ----------
    def _create_dashboard_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Dashboard", font=QFont("Arial", 16, QFont.Bold)))
        layout.addWidget(QLabel("Your Attendance Percentage:"))
        progress = QProgressBar()
        progress.setValue(85)
        progress.setFixedHeight(18)
        progress.setStyleSheet("""
            QProgressBar { border: 1px solid #DDD; border-radius:6px; background:#fff; }
            QProgressBar::chunk { background-color: #4CAF50; }
        """)
        layout.addWidget(progress)
        layout.addWidget(ChartCanvas(self, width=6, height=2.8))
        layout.addStretch()
        return page

    def _create_courses_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("My Courses", font=QFont("Arial", 16, QFont.Bold)))
        for c in ["Physics", "Chemistry", "Mathematics", "IP"]:
            layout.addWidget(self._card(c))
        layout.addStretch()
        return page

    def _create_marks_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Marks", font=QFont("Arial", 16, QFont.Bold)))
        marks = {"Maths": "90%", "Science": "88%", "English": "85%", "Computer Science": "95%"}
        for k, v in marks.items():
            layout.addWidget(self._card(f"{k}: {v}"))
        layout.addStretch()
        return page

    def _create_messages_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Messages", font=QFont("Arial", 16, QFont.Bold)))
        for m in [
            "Reminder: Submit your project by Friday",
            "New course available: Introduction to Python",
            "Feedback on your last assignment"
        ]:
            layout.addWidget(self._card(m))
        layout.addStretch()
        return page

    def _create_notifications_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Notifications", font=QFont("Arial", 16, QFont.Bold)))
        for n in ["Exam results are out!", "New message from professor", "Assignment deadline approaching"]:
            layout.addWidget(self._card(n))
        layout.addStretch()
        return page

    def _create_calendar_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Calendar", font=QFont("Arial", 16, QFont.Bold)))
        layout.addWidget(QCalendarWidget())
        layout.addStretch()
        return page

    def _create_settings_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Settings", font=QFont("Arial", 16, QFont.Bold)))
        form = QFormLayout()
        form.addRow("Name:", QLineEdit(self.username))
        form.addRow("Email:", QLineEdit(""))
        form.addRow("Password:", QLineEdit("******"))
        layout.addLayout(form)
        layout.addStretch()
        return page

    # ---------- Helper ----------
    def _card(self, text, width_hint=None):
        card = QFrame()
        card.setStyleSheet("background-color:#FFFFFF; border:1px solid #E6E9EE; border-radius:8px;")
        v = QVBoxLayout(card)
        lbl = QLabel(text)
        lbl.setWordWrap(True)
        lbl.setFont(QFont("Arial", 12))
        v.addWidget(lbl)
        if width_hint:
            card.setFixedWidth(width_hint)
        return card

    def switch_page(self, index):
        if 0 <= index < self.stacked.count():
            self.stacked.setCurrentIndex(index)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Dashboard("Aashish Raj")
    win.show()
    sys.exit(app.exec())
