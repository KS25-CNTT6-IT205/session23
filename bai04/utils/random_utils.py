import random
import string

def generate_assignment_code():
    print("----- SINH MÃ BÀI TẬP -----")
    characters = string.ascii_uppercase + string.digits
    random_str = "".join(random.choices(characters, k=4))
    code = f"PY-{random_str}"
    print(f"Mã bài tập của bạn là: {code}")
    return code