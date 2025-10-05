from dataclasses import dataclass

@dataclass
class User:
    first_name: str
    last_name: str
    email: str
    phone: str
    gender: str
    date_of_birth: str
    subjects: str
    hobbies: str
    picture: str
    address: str
    state: str
    city: str