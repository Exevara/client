import socket
import json

HOST = "127.0.0.1"
PORT = 18520


def send_data(payload):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

        s.sendall(json.dumps(payload).encode())

        data = s.recv(65536)

        print("Response:", data.decode())


if __name__ == "__main__":
    send_data({"message": "hello exevara Johnny"})
