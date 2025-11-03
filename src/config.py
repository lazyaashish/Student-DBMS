# config.py
# Edit only if you want to change MySQL credentials / DB behavior.

MYSQL_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "123456",   # change if you set a different root password
    "database": "school",
    "auth_plugin": "mysql_native_password"
}

# If you want to force SQLite (no MySQL), set FORCE_SQLITE = True
FORCE_SQLITE = False
