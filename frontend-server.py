from http.server import HTTPServer, SimpleHTTPRequestHandler
import os
import urllib.request
import json

class CORSRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        # Proxy API requests to backend service
        if self.path.startswith('/api/'):
            try:
                backend_url = f'http://backend-service:5000{self.path}'
                print(f'Proxying request to: {backend_url}')
                response = urllib.request.urlopen(backend_url)
                data = response.read()

                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(data)
                return
            except Exception as e:
                print(f'Error proxying to backend: {e}')
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                error_msg = json.dumps({"error": str(e)})
                self.wfile.write(error_msg.encode())
                return
        else:
            # Serve static files
            super().do_GET()

if __name__ == '__main__':
    os.chdir('/app')
    server = HTTPServer(('0.0.0.0', 8080), CORSRequestHandler)
    print('Frontend server running on port 8080...')
    server.serve_forever()
