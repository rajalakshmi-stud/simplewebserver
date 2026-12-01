
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8000

class MyHandler(SimpleHTTPRequestHandler):
    pass

server = HTTPServer(("127.0.0.1", PORT), MyHandler)

print("Simple Web Server Started!")
print("Server running at http://127.0.0.1:8000")

server.serve_forever()
