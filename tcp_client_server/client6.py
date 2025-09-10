
# Heartbeat() 

import socket
import time

# Constants
SERVER_HOST = '127.0.0.1'
SERVER_PORT = 65432
HEARTBEAT_INTERVAL = 5  # seconds
MAX_HEARTBEATS = 5  # Number of heartbeats to send before terminating

def send_heartbeat():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((SERVER_HOST, SERVER_PORT))
        heartbeat_count = 0  # Initialize a counter for heartbeats

        while heartbeat_count < MAX_HEARTBEATS:
            try:
                # Send heartbeat message
                s.sendall("HEARTBEAT".encode('utf-8'))
                print("Heartbeat sent.")

                # Wait for server acknowledgment
                response = s.recv(1024).decode('utf-8')

                if response == "ACK":
                    print("Received ACK from server.")

                heartbeat_count += 1  # Increment the counter after each heartbeat
                time.sleep(HEARTBEAT_INTERVAL)

            except Exception as e:
                print(f"Error: {e}")
                break

    print("Heartbeat loop terminated after 5 iterations.")

if __name__ == "__main__":
    send_heartbeat()
