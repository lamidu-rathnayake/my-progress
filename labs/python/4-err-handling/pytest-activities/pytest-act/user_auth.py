class InvalidCredentialsError(Exception):
    def __init__(self , message: str = "Invalid username or password"):
        self.message = message
        super().__init__(self.message)

def login(username: str, password: str) -> str:
    if not username or not password:
        raise ValueError("username or password cannot be empty")

    stored_username = "admin"
    stored_password = "password123"

    if username != stored_username or password != stored_password:
        raise InvalidCredentialsError()

    return f"Welcome, {username}!"


