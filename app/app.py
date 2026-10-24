from http.server import BaseHTTPRequestHandler, HTTPServer

APP_VERSION = "1.0.0"


class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

        message = f"""
        <html>
          <body>
            <h1>DevOps Lab Application</h1>
            <p>Version: {APP_VERSION}</p>
            <p>Deployment workflow is under development</p>
          </body>
        </html>
        """
        self.wfile.write(message.encode())

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), AppHandler)
    print(f"Application {APP_VERSION} running on port 8000")
    server.serve_forever()

'''server = HTTPServer(("127.0.0.1", 8000), AppHandler)
print(f"Application {APP_VERSION} running on port 8000")
server.serve_forever()'''
