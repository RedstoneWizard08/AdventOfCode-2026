import os
import requests

from dotenv import load_dotenv

load_dotenv()

token = os.environ["AOC_SESSION"]
sess = requests.Session()
sess.cookies["session"] = token

days = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
]

for day in days:
    url = f"https://adventofcode.com/2026/day/{day}/input"
    data = sess.get(url).text

    with open(f"problem{day}/input.txt", "w") as f:
        f.write(data)
