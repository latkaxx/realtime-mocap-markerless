import socket
import json

class Streamer:
    def __init__(self, ip: str = "127.0.0.1", port: int = 7000):
        self.ip = ip
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def send_data(self, data: dict):
        try:
            json_data = json.dumps(data)
            self.sock.sendto(json_data.encode('utf-8'), (self.ip, self.port))
        except Exception as e:
            print(f"Error sending UDP data: {e}")

    def close(self):
        self.sock.close()