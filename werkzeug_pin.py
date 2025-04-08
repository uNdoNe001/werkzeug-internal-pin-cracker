import os
from flask import Flask
from werkzeug.debug import get_pin_and_cookie_name

app = Flask(__name__)
pin, cookie_name = get_pin_and_cookie_name(app)
print(f"[+] Werkzeug PIN: {pin}")
print(f"[+] Cookie Name: {cookie_name}")

# to be run internally on werkzeug server with python3
