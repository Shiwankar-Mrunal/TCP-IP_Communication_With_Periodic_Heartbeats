
import socket
import threading
import time

# Constants
HOST = '127.0.0.1'  # Localhost
PORT = 65432        # Port to listen on
HEARTBEAT_TIMEOUT = 10  # Timeout in seconds for missing heartbeats
MAX_HEARTBEATS = 5      # Maximum number of heartbeats before terminating

# Dictionary to store client information
clients = {}

def handle_client(client_socket, client_address):
    global clients
    print(f"Connected to {client_address}")
    last_heartbeat = time.time()
    heartbeat_count = 0  # Counter to track the number of heartbeats received

    while heartbeat_count < MAX_HEARTBEATS:
        try:
            # Set socket timeout to avoid blocking indefinitely
            client_socket.settimeout(HEARTBEAT_TIMEOUT)
            
            # Receive heartbeat message (blocking)
            message = client_socket.recv(1024)
            
            if not message:
                break  # Client has disconnected

            if message.decode('utf-8') == "HEARTBEAT":
                print(f"Received heartbeat from {client_address}")
                last_heartbeat = time.time()  # Reset heartbeat timer
                client_socket.sendall("ACK".encode('utf-8'))  # Acknowledge the heartbeat
                heartbeat_count += 1  # Increment heartbeat count

        except socket.timeout:
            # Check if the client has timed out
            if time.time() - last_heartbeat > HEARTBEAT_TIMEOUT:
                print(f"Client {client_address} has timed out.")
                break

        except Exception as e:
            print(f"Error with client {client_address}: {e}")
            break

    client_socket.close()
    del clients[client_address]
    print(f"Client {client_address} disconnected after {heartbeat_count} heartbeats.")

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"Server listening on {HOST}:{PORT}")

    while True:
        client_socket, client_address = server_socket.accept()
        clients[client_address] = client_socket
        client_thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
        client_thread.start()

if __name__ == '__main__':
    start_server()
