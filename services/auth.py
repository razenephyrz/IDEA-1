from models.user import User
from utils.file_handler import FileHandler
from werkzeug.security import check_password_hash
import config

class Authentication:
    
    @staticmethod
    def get_users() -> list[User]:
        return FileHandler.load_user(config.USERS_FILE)
    
    @staticmethod
    def check_status(admin_status_instance: User):
        temp = input("Apakah anda admin? (y/n)  ")
        if temp == "y":
            check = int(input("Masukkan code admin: ")) 
            return check == admin_status_instance.admin_code
        return False       
    
    @staticmethod
    def register(users: list[User], username: str, email: str, password: str, ip: str, is_admin: bool) -> User:
        if any(item.username == username for item in users):
            raise ValueError("Username telah terpakai")
        if any(item.email == email for item in users):
            raise ValueError("Email telah terpakai")
        if any(item.ip == ip for item in users):
            raise ValueError("IP sudah terpakai")
        new_user = User(username, email, password, ip, is_admin)
        users.append(new_user)
        FileHandler.save("users.json", users)
        return new_user
    
    @staticmethod
    def login_password(value: User):
        password = input("Masukkan password: ")
        return check_password_hash(value.password, password)
    
    
    @staticmethod
    def login(users: list[User], email: str, password: str):
        if not any(item.email == email for item in users):
            raise ValueError("Maaf, email tidak terdaftar, silahkan register")
        check_pass = Authentication.login_password(password)
        if not check_pass:
            raise ValueError("Maaf, password salah")
        else:
            return True