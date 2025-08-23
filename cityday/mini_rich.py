from dotenv import load_dotenv
load_dotenv()
import os
from rich import print

api_key = os.getenv("KEY")
print({"KEY": api_key})