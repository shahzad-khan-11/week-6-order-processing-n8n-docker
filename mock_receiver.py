import json
from http.server import HTTPServer, BaseHTTPRequestHandler
import sys

class NotificationHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/notify':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_data.decode('utf-8'))
                status = data.get("status", "UNKNOWN")
                order_id = data.get("order_id", "N/A")
                message = data.get("message", "")
                amount = data.get("amount", "0")

                # Print formatted log to standard output
                print("=" * 60, flush=True)
                print(f"[MOCK NOTIFICATION RECEIVED]", flush=True)
                print(f"  Order ID : {order_id}", flush=True)
                print(f"  Status   : {status.upper()}", flush=True)
                print(f"  Amount   : INR {amount}", flush=True)
                print(f"  Message  : {message}", flush=True)
                print("=" * 60 + "\n", flush=True)
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"status": "acknowledged", "order_id": order_id}).encode('utf-8'))
            except Exception as e:
                print(f"Error parsing request: {str(e)}", file=sys.stderr, flush=True)
                self.send_response(400)
                self.end_headers()
                self.wfile.write(b'{"error": "Invalid JSON format"}')
        else:
            self.send_response(404)
            self.end_headers()

def run(server_class=HTTPServer, handler_class=NotificationHandler, port=5000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f"Mock Notification Receiver running on port {port}...", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Mock Notification Receiver...", flush=True)
        httpd.server_close()

if __name__ == '__main__':
    run()
