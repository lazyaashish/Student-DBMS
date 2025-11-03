import sys
import os
import sqlite3
import mysql.connector
from hashlib import sha256
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit,
    QPushButton, QHBoxLayout, QCheckBox, QMessageBox
)
from PySide6.QtGui import QFont, QPixmap
from PySide6.QtCore import Qt
from config import MYSQL_CONFIG, FORCE_SQLITE
from dashboard import Dashboard

ASSETS_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), os.pardir, "assets"))


# ---------------- DATABASE HANDLER ---------------- #
class DBHandler:
    def __init__(self):
        self.use_mysql = False
        self.mysql_conn = None
        self.sqlite_conn = None
        if not FORCE_SQLITE:
            try:
                self.mysql_conn = mysql.connector.connect(**MYSQL_CONFIG)
                cursor = self.mysql_conn.cursor()
                cursor.execute("CREATE DATABASE IF NOT EXISTS {}".format(MYSQL_CONFIG["database"]))
                cursor.close()
                self.use_mysql = True
            except Exception:
                self.use_mysql = False

        if not self.use_mysql:
            db_path = os.path.join(os.path.dirname(__file__), "..", "data.db")
            db_path = os.path.normpath(db_path)
            self.sqlite_conn = sqlite3.connect(db_path)
            self._ensure_sqlite_schema()

    def _ensure_sqlite_schema(self):
        c = self.sqlite_conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                email TEXT,
                password TEXT NOT NULL
            )
        """)
        # Sample users
        c.execute("SELECT COUNT(*) FROM students")
        if c.fetchone()[0] == 0:
            c.executemany(
                "INSERT INTO students (name, email, password) VALUES (?, ?, ?)",
                [
                    ("John Doe", "john@example.com", sha256("password123".encode()).hexdigest()),
                    ("Jane Smith", "jane@example.com", sha256("mypassword".encode()).hexdigest()),
                    ("Aashish Raj", "aashish@example.com", sha256("123456".encode()).hexdigest())
                ]
            )
            self.sqlite_conn.commit()

    def create_student(self, name, password, email=None):
        password_hash = sha256(password.encode()).hexdigest()
        if self.use_mysql:
            try:
                cur = self.mysql_conn.cursor()
                cur.execute("USE {}".format(MYSQL_CONFIG["database"]))
                cur.execute(
                    "INSERT INTO students (name, email, password) VALUES (%s, %s, %s)",
                    (name, email if email else "", password_hash)
                )
                self.mysql_conn.commit()
                cur.close()
                return True
            except mysql.connector.Error:
                return False
        else:
            try:
                c = self.sqlite_conn.cursor()
                c.execute(
                    "INSERT INTO students (name, email, password) VALUES (?, ?, ?)",
                    (name, email if email else "", password_hash)
                )
                self.sqlite_conn.commit()
                return True
            except sqlite3.IntegrityError:
                return False

    def validate_login(self, name, password):
        password_hash = sha256(password.encode()).hexdigest()
        if self.use_mysql:
            cur = self.mysql_conn.cursor(dictionary=True)
            cur.execute("USE {}".format(MYSQL_CONFIG["database"]))
            cur.execute("SELECT * FROM students WHERE name=%s AND password=%s", (name, password_hash))
            r = cur.fetchone()
            cur.close()
            return r is not None
        else:
            c = self.sqlite_conn.cursor()
            c.execute("SELECT * FROM students WHERE name=? AND password=?", (name, password_hash))
            return c.fetchone() is not None


# ---------------- LOGIN WINDOW ---------------- #
class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.db = DBHandler()
        self.setWindowTitle("Login - Student Database Management System")
        self.setFixedSize(420, 460)
        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f5f7fa;
                color: #222;
                font-family: Arial;
                font-size: 14px;
            }
            QLineEdit {
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 6px;
                background: #ffffff;
                color: #222;
            }
            QLabel {
                color: #222;
            }
            QPushButton {
                border-radius: 6px;
                font-weight: bold;
                padding: 8px;
            }
        """)

        layout = QVBoxLayout()
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(10)

        # Logo
        logo = QLabel()
        logo.setAlignment(Qt.AlignCenter)
        logo_path = os.path.join(ASSETS_DIR, "logo.png")
        if os.path.exists(logo_path):
            pix = QPixmap(logo_path).scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            logo.setPixmap(pix)
        else:
            logo.setText("SDMS")
            logo.setFont(QFont("Arial", 24, QFont.Bold))
            logo.setStyleSheet("color: #2f80ed;")
        layout.addWidget(logo)

        title = QLabel("Welcome to Student DBMS")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #2f80ed; margin-bottom: 10px;")
        layout.addWidget(title)

        # Name field
        layout.addWidget(QLabel("Name"))
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter your name")
        layout.addWidget(self.name_input)

        # Password field
        layout.addWidget(QLabel("Password"))
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_input)

        # Show password checkbox
        self.show_password = QCheckBox("Show Password")
        self.show_password.toggled.connect(
            lambda checked: self.password_input.setEchoMode(QLineEdit.Normal if checked else QLineEdit.Password)
        )
        layout.addWidget(self.show_password)

        # Buttons
        self.login_btn = QPushButton("Sign In")
        self.login_btn.setStyleSheet("background-color: #2f80ed; color: white;")
        self.signup_btn = QPushButton("Sign Up")
        self.signup_btn.setStyleSheet("background-color: #e0e0e0; color: #222;")
        layout.addWidget(self.login_btn)
        layout.addWidget(self.signup_btn)

        self.login_btn.clicked.connect(self.handle_login)
        self.signup_btn.clicked.connect(self.handle_signup)
        layout.addStretch()
        self.setLayout(layout)

    # --- Handlers ---
    def handle_login(self):
        name = self.name_input.text().strip()
        password = self.password_input.text()
        if not name or not password:
            QMessageBox.warning(self, "Missing Fields", "Please enter both name and password.")
            return
        if self.db.validate_login(name, password):
            self.hide()
            self.dashboard = Dashboard(name)
            self.dashboard.show()
        else:
            QMessageBox.warning(self, "Login Failed", "Invalid username or password.")

    def handle_signup(self):
        name = self.name_input.text().strip()
        password = self.password_input.text()
        if not name or not password:
            QMessageBox.warning(self, "Missing Fields", "Please fill in all fields.")
            return
        if self.db.create_student(name, password):
            QMessageBox.information(self, "Success", "Account created successfully!")
        else:
            QMessageBox.warning(self, "Error", "Account already exists.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = LoginWindow()
    w.show()
    sys.exit(app.exec())
