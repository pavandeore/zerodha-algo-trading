import os

from dotenv import load_dotenv
from kiteconnect import KiteConnect

load_dotenv()

def get_kite():
    kite = KiteConnect(api_key=os.getenv("API_KEY"))
    kite.set_access_token(os.getenv("ACCESS_TOKEN"))
    return kite