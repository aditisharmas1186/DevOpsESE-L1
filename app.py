from http.server import HTTPServer, BaseHTTPRequestHandler

class NewsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        html = """
        <html>
        <head><title>Newsfeed App</title></head>
        <body>
            <h1>Newsfeed App is Running!</h1>
            <p>Successfully deployed via Kubernetes NodePort 30007</p>
            <ul>
                <li>Deployment: newsfeed-app</li>
                <li>Service: NodePort 30007</li>
                <li>Status: Active</li>
            </ul>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8080), NewsHandler)
    print('Newsfeed app running on port 8080...')
    server.serve_forever()
