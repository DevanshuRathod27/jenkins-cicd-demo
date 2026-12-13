from http.server import HTTPServer, BaseHTTPRequestHandler

def get_message():
    return "Hello from Jenkins CI/CD v2!"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(get_message().encode())

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
