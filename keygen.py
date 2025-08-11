import random
import string

KEY_PREFIX = "cfxk_"
PART1_LENGTH = 22
PART2_LENGTH = 6
CHARSET = string.ascii_letters + string.digits
OUTPUT_FILE = "unchecked_keys.txt"

def generate_cfxk_key():
    part1 = ''.join(random.choices(CHARSET, k=PART1_LENGTH))
    part2 = ''.join(random.choices(CHARSET, k=PART2_LENGTH))
    return f"{KEY_PREFIX}{part1}_{part2}"

def generate_multiple_keys(amount):
    keys = [generate_cfxk_key() for _ in range(amount)]
    with open(OUTPUT_FILE, "w") as f:
        for key in keys:
            f.write(key + "\n")
    return keys

if __name__ == "__main__":
    amount = 10  # default amount, change as needed
    keys = generate_multiple_keys(amount)
    for key in keys:
        print(key)
