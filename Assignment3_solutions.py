
import re
import random
import socket
import sqlite3
from typing import List, Tuple, Optional

def classify_number_prompt() -> str:
    while True:
        try:
            s = input("Enter an integer: ")
            n = int(s)
            if n > 0:
                return "Positive"
            if n < 0:
                return "Negative"
            return "Zero"
        except ValueError:
            print("Invalid integer. Please try again.")

def calculate_average(*args):
    """Return the average of the provided numeric arguments. Returns 0.0 if no arguments."""
    if not args:
        return 0.0
    total = 0.0
    count = 0
    for a in args:
        total += a
        count += 1
    return total / count

def get_valid_number(prompt: str = "Enter a number: ") -> float:
    while True:
        try:
            s = input(prompt)
            return float(s)
        except ValueError:
            print("Invalid number. Please enter a valid numeric value.")

def write_and_read_names(names: List[str], filename: str = "names.txt") -> List[str]:
    with open(filename, "w", encoding="utf-8") as f:
        for name in names:
            f.write(f"{name}\n")
    read_names = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            read_names.append(line.rstrip("\n"))
    return read_names

def celsius_to_fahrenheit(c_list: List[float]) -> List[float]:
    return list(map(lambda c: c * 9/5 + 32, c_list))

def divide_numbers(numerator, denominator) -> Optional[float]:
    try:
        result = numerator / denominator
        return result
    except ZeroDivisionError:
        print("Error: Division by zero.")
        return None
    except TypeError:
        print("Error: Invalid input types for division.")
        return None

class NegativeNumberError(Exception):
    pass

def check_positive(n):
    if n < 0:
        raise NegativeNumberError("Number is negative")

def random_integers_and_average(count: int = 10, a: int = 1, b: int = 100) -> Tuple[List[int], float]:
    nums = [random.randint(a, b) for _ in range(count)]
    avg = sum(nums) / len(nums) if nums else 0.0
    return nums, avg

def extract_emails(text: str) -> List[str]:
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    return re.findall(pattern, text)

def validate_date_yyyy_mm_dd(date_str: str) -> bool:
    pattern = r'^(19|20)\d{2}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$'
    return bool(re.match(pattern, date_str))

def replace_word(text: str, old: str, new: str) -> str:
    pattern = re.compile(re.escape(old))
    return pattern.sub(new, text)

def split_by_non_alnum(text: str) -> List[str]:
    return [tok for tok in re.split(r'[^0-9A-Za-z]+', text) if tok]

def start_simple_server(host: str = "127.0.0.1", port: int = 65432, backlog: int = 1, message: str = "Hello from server!"):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind((host, port))
        s.listen(backlog)
        conn, addr = s.accept()
        with conn:
            conn.sendall(message.encode("utf-8"))
    except Exception as e:
        print("Server error:", e)
    finally:
        s.close()

def start_simple_client(host: str = "127.0.0.1", port: int = 65432, buffer_size: int = 1024) -> Optional[str]:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.connect((host, port))
        data = s.recv(buffer_size)
        return data.decode("utf-8")
    except Exception as e:
        print("Client error:", e)
        return None
    finally:
        s.close()

def explain_api_and_requests() -> str:
    return (
        "An API (Application Programming Interface) is a set of rules that allows programs to "
        "communicate. To make a GET request with the requests library:\n"
        "import requests\n"
        "resp = requests.get('https://api.example.com/data')\n"
        "if resp.status_code == 200:\n"
        "    data = resp.json()\n"
    )

def sqlite_example_steps(db_path: str = "example.db") -> None:
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS people(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT);")
    cur.execute("INSERT INTO people(name) VALUES (?)", ("Alice",))
    conn.commit()
    cur.execute("SELECT id, name FROM people;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

if __name__ == "__main__":
    pass
