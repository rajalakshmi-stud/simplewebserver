# EX01 Developing a Simple Webserver
## Date: 01-12-2026

## AIM:
To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
 
import http.server
import socketserver
import platform
import os

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            specs = f"""
            <html>
            <head>
                <title>Windows Specifications</title>
                <style>
                    body {{
                        font-family: Arial;
                        background-color: lightblue;
                        text-align: center;
                        padding: 30px;
                    }}
                    .box {{
                        background: white;
                        padding: 25px;
                        border-radius: 10px;
                        display: inline-block;
                    }}
                </style>
            </head>
            <body>
                <div class="box">
                    <h1>Windows Specifications</h1>
                    <p><b>System:</b> {platform.system()}</p>
                    <p><b>Computer Name:</b> {platform.node()}</p>
                    <p><b>Windows Version:</b> {platform.version()}</p>
                    <p><b>Processor:</b> {platform.processor()}</p>
                    <p><b>Architecture:</b> {platform.machine()}</p>
                    <p><b>Python Version:</b> {platform.python_version()}</p>
                </div>
            </body>
            </html>
            """
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(specs.encode())
        else:
            self.send_error(404, "Page Not Found")

with socketserver.TCPServer(("", PORT), MyHandler) as server:
    print(f"Server running at http://127.0.0.1:{PORT}")
    server.serve_forever()



## OUTPUT:
<img width="1897" height="895" alt="image" src="https://github.com/user-attachments/assets/b1090458-3615-4f49-b966-5ad790104b20" />
<img width="1917" height="902" alt="image" src="https://github.com/user-attachments/assets/6b810254-2c9b-4bb8-9ce2-3d882ee49645" />



## RESULT:
The program for implementing simple webserver is executed successfully.
