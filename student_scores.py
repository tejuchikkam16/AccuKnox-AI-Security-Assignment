import requests
import matplotlib.pyplot as plt
import threading
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

students = [
    {"name": "Ravi", "score": 85},
    {"name": "Priya", "score": 90},
    {"name": "Rahul", "score": 75},
    {"name": "Sneha", "score": 95},
    {"name": "Kiran", "score": 80}
]

class StudentAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        response = json.dumps(students).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(response)

    def log_message(self, *args):
        pass

server = HTTPServer(("localhost", 8000), StudentAPI)
thread = threading.Thread(target=server.serve_forever)
thread.daemon = True
thread.start()

url = "http://localhost:8000"
response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()

names = [student["name"] for student in data]
scores = [student["score"] for student in data]

average = sum(scores) / len(scores)

print("Student Scores:", data)
print("Average Score:", average)

plt.bar(names, scores)
plt.xlabel("Students")
plt.ylabel("Test Scores")
plt.title("Student Test Scores")
plt.ylim(0, 100)
plt.show()

server.shutdown()
server.server_close()