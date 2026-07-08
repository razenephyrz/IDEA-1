from models.user import User
from utils.file_handler import FileHandler
from werkzeug.security import check_password_hash

class Authentication:
    
    @staticmethod
    def get_users() -> list[User]:
        return FileHandler.load_user("users.json")
    
    @staticmethod
    def check_email(data: list[User]):
        value = input("Masukkan email anda: ")
        for item in data:
            if value == item.email:
                print("Maaf email sudah digunakan")
                return False
        return value
    
    @staticmethod
    def check_username(data: list[User]):
        value = input("Masukkan username anda: ")
        for item in data:
            if value == item.username:
                print("Maaf username sudah terpakai, masukkan lagi")
                return False
        return value
    
    @staticmethod
    def check_ip(data: list[User]):
        value = input("Masukkan IP anda: ")
        for item in data:
            if value == item.ip:
                print("Maaf IP ini sudah terdaftar")
                return False
        return value
    
    @staticmethod
    def check_status():
        passcode = User.admin_code
        temp = input("Apakah anda admin? (y/n)  ")
        if temp == "y":
            check = int(input("Masukkan code admin: ")) 
            if check == passcode:
                return True
            else:
                return False
        else:
            return False       
    
    @staticmethod
    def register(data: list[User]):
        users = Authentication.get_users()
        username = Authentication.check_username(users)
        if not username:
            print("Maaf, username telah terpakai")
            while True:
                username = Authentication.check_username(users)
                if username:
                    break
                
        email = Authentication.check_email(users)
        if not email:
            print("Maaf email sudah terpakai")
            while True:
                email = Authentication.check_email(users)
                if email:
                    break
                
        password = input("Masukkan password anda: ")
        
        ip = Authentication.check_ip(users)
        if not ip:
            print("Maaf IP sudah terpakai")
            while True:
                ip = Authentication.check_ip(users)
                if ip:
                    break
                
        admin_status = Authentication.check_status()
        
        newuser = User(username, email, password, ip, admin_status)
        data.append(newuser)
        FileHandler.save("users.json", data)
    
    @staticmethod
    def login_email(data: list[User]):
        email = input("Masukkan email anda: ")
        for item in data:
            if item.email == email:
                return item
        return False
    
    @staticmethod
    def login_password(value: User):
        password = input("Masukkan password: ")
        return check_password_hash(value.password, password)
    
    
    @staticmethod
    def login():
        users = Authentication.get_users()
        account = Authentication.login_email(users)
        if not account:
            print("Maaf email tidak terdaftar")
            check = input("Apakah anda ingin mendaftar? (y/n): ")
            if check == 'y':
                Authentication.register(users)
                print("Terima kasih telah bergabung, silahkan login kembali")
            else:
                return False
            while True:
                account = Authentication.login_email(users)
                if account:
                    break

        password = Authentication.login_password(account)
        if not password:
            print("Maaf, password salah")
            while True:
                password = Authentication.login_password(account)
                if password:
                    break
        else:
            return account