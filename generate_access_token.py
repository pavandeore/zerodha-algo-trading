import os
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from dotenv import load_dotenv, set_key
from kiteconnect import KiteConnect

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

kite = KiteConnect(api_key=API_KEY)

class CallbackHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)

        if "request_token" not in query:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"Missing request_token")
            return

        request_token = query["request_token"][0]

        try:
            session = kite.generate_session(
                request_token = request_token,
                api_secret = API_SECRET,
            )

            access_token = session["access_token"]
            set_key(".env", "ACCESS_TOKEN", access_token)

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(
                b"""
                    <h2> Login success </h2>
                    <p> you can close this window </p>
                """
            )
            print("access_token saved in .env")

        finally:
            threading.Thread(target=self.server.shutdown).start()


server = HTTPServer(("127.0.0.1", 8765), CallbackHandler)

print("waiting for zerodha login")

webbrowser.open(kite.login_url())

server.serve_forever()

