import string
import random

url_db = {}

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def shorten_url(long_url):
    code = generate_short_code()
    url_db[code] = long_url
    return f"http://short.ly/{code}"

def redirect(code):
    return url_db.get(code, "Not found")

# Demo
short = shorten_url("https://example.com/very/long/url")
print("Short URL:", short)

code = short.split("/")[-1]
print("Original URL:", redirect(code))