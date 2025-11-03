# 🎓 Student Database Management System (Python + PySide6 + MySQL)

A modern **Student Database Management System (SDMS)** built with **Python (PySide6 GUI)** and **MySQL**, designed to manage student data such as attendance, marks, and courses — all through a professional, interactive dashboard.

---

## 🚀 Features

- 🧩 Secure login system  
- 💻 PySide6-based modern GUI  
- 📊 Interactive dashboard with charts (Matplotlib)  
- 🗓️ Calendar and event view  
- 📚 Courses and marks tracking  
- 🔔 Notifications & messages panel  
- 🧠 MySQL database integration  
- 🖼️ Sidebar with JPEG/PNG icons  

---

## 🧱 Project Structure
```
Student-Database-Management-System/
│
├── src/
│   ├── main.py
│   ├── login.py
│   ├── dashboard.py
│   └── database.sql
│
├── assets/
│   ├── logo.png
│   ├── dashboard.jpg
│   ├── courses.jpg
│   ├── marks.jpg
│   ├── messages.jpg
│   ├── notifications.jpg
│   ├── calendar.jpg
│   └── settings.jpg
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Install Dependencies
Make sure **Python 3.10+** is installed.  
Then install the required packages:
```bash
pip install -r requirements.txt
```

**requirements.txt**
```
PySide6
matplotlib
mysql-connector-python
```

---

### 2️⃣ Install MySQL
Download and install **MySQL Community Server** from  
👉 [https://dev.mysql.com/downloads/installer/](https://dev.mysql.com/downloads/installer/)

During setup:
- Username: `root`  
- Password: `123456` (or update inside `login.py`)  
- Port: `3306`

---

### 3️⃣ Create Database
After installing MySQL, open the MySQL shell or MySQL Workbench and run:
```sql
CREATE DATABASE school;
USE school;

CREATE TABLE students (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100),
  email VARCHAR(100),
  password VARCHAR(100)
);

INSERT INTO students (name, email, password)
VALUES ('Aashish Raj', 'aashish@example.com', '1234');
```

---

### 4️⃣ Run the Application
```bash
python src/main.py
```

---

## 🧩 Common Fixes

| Issue | Solution |
|-------|-----------|
| `Can't connect to MySQL` | Ensure MySQL is installed, running, and password matches in `login.py`. |
| `QPixmap::scaled: Pixmap is a null pixmap` | Check that all `.jpg` images exist in `/assets`. |
| `Unknown property box-shadow` | Old CSS removed — not a problem. |
| White text on white background | Fixed in stylesheets. |

---

## 🧰 Tech Stack
- **Language:** Python 3.12+  
- **GUI:** PySide6 (Qt for Python)  
- **Database:** MySQL  
- **Visualization:** Matplotlib  

---

## 👨‍💻 Author
**Aashish Raj**  
💼 [LinkedIn Profile](https://www.linkedin.com/in/aashish-raj-21369a38b/)  

If you find this project helpful, don’t forget to ⭐ it on GitHub!

---

## 📜 License
Free for educational and personal use.  
Attribution required if redistributed or modified.
