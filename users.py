import hashlib
from storage import Storage

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = hashlib.sha256("admin123".encode()).hexdigest()


class UserSystem:
    def __init__(self):
        self.filename = "users.json"
        self.users = Storage.load(self.filename, [])

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def register(self, username, password):
        if len(password) < 6:
            return False, "Password must be at least 6 characters."
        if username == ADMIN_USERNAME:
            return False, "Username not allowed."
        if any(user["username"] == username for user in self.users):
            return False, "Username already exists."
        hashed = self.hash_password(password)
        self.users.append({"username": username, "password": hashed})
        Storage.save(self.filename, self.users)
        return True, "Registration successful."

    def login(self, username, password):
        hashed = self.hash_password(password)
        if username == ADMIN_USERNAME and hashed == ADMIN_PASSWORD:
            return "admin"
        for user in self.users:
            if user["username"] == username and user["password"] == hashed:
                return "user"
        return None
