class User:
    def __init__(
        self,
        username: str,
        email: str,
        password: str,   
        ip: str | None = None,
        admin: bool=False,
    ):
        self._username = self._validate_username(username)
        self._email = self._validate_email(email)
        self._password = self._validate_password(password)
        self._ip = self._validate_ip(ip)
        self._admin = self._validate_admin(admin)
        self._admin_code = 413429
    
    @staticmethod
    def admin_code(self) -> int:
        return self._admin_code
        
    
    @staticmethod
    def _validate_admin(value: bool) -> bool:
        if not isinstance(value, bool):
            raise TypeError("Masukkan True atau False, tidak bisa yang lain")
        return value
    
    @staticmethod
    def _validate_username(value: str) -> str:
        if not isinstance(value, str):
            raise TypeError("Input invalid, silahkan masukkan nama anda")
        
        value = value.strip()
        if not value:
            raise ValueError("Username tidak boleh kosong")
        return value
    
    @staticmethod
    def _validate_email(value: str) -> str:
        if not isinstance(value, str):
            raise TypeError("Masukkan email yang valid")
        
        value = value.strip()
        if not value:
            raise ValueError("Email tidak boleh kosong")
        
        email_list = [
            "@gmail.com",
            "@yahoo.id",
            "@yahoo.com",
            "@icloud.com",
            "@zoho.com",
            "@protonmail.com",
            "@outlook.com",
        ]
        
        if not any(value.endswith(domain) for domain in email_list):
            raise ValueError("Silahkan masukkan email yang valid")
        
        return value
    
    @staticmethod
    def _validate_password(value: str) -> str:
        if not isinstance(value, str):
            raise TypeError("Masukkan password yang valid")
        
        value = value.strip()
        if not value:
            raise ValueError("Password tidak boleh kosong")
        return value
    
    @staticmethod
    def _validate_ip(value: str) -> str:
        if value is None:
            return None
        if not isinstance(value, str):
            raise TypeError("Masukkan IP yang valid")
        
        value = value.strip()
        
        if not value:
            raise ValueError("IP tidak boleh kosong")
        
        return value
            
    @property
    def username(self) -> str:
        return self._username
    
    @property
    def password(self) -> str:
        return self._password
    
    @property
    def email(self) -> str:
        return self._email
    
    @property
    def ip(self) -> str | None:
        return self._ip
    
    @property
    def admin(self) -> bool:
        return self._admin
    
    @username.setter
    def username(self, new_value: str):
        self._username = self._validate_username(new_value)
        
    @email.setter
    def email(self, new_value: str):
        self._email = self._validate_email(new_value)
        
    @password.setter
    def password(self, new_value: str):
        self._password = self._validate_password(new_value)
        
    @ip.setter
    def ip(self, new_value: str):
        self._ip = self._validate_ip(new_value)
    
    @admin.setter
    def admin(self, new_value: bool):
        self._admin = self._validate_admin(new_value)
        
    def to_dict(self):
        return {
            "username" : self.username,
            "email" : self.email,
            "ip" : self.ip
        }
    
    @classmethod
    def from_dict(cls, data):
        required = {"username", "email", "password"}
        for key in required:
            if key not in data:
                raise ValueError("Data tidak ada")
        return cls(
            username = data["username"],
            email = data["email"],
            password=data["password"],
            ip = data.get("ip")
        )
    
    def __repr__(self):
        return (
            f"User("
            f"username={self.username!r}, "
            f"email={self.email!r}, "
            f"ip={self.ip!r})"
        )