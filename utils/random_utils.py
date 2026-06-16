import random
import string

def generate_assignment_code():
    characters = string.ascii_uppercase + string.digits
    code = ""
    for _ in range(4):
        code += random.choice(characters)
    return f"PY-{code}"