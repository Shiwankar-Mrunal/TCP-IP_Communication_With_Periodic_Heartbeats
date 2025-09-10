import socket
import threading

HOST =  '127.0.0.1'
PORT = 65432

def handle_client(a,b):
    try:
        # Wait for a client to connect
        client_socket, client_address = server_socket.accept()
        print(f"Connected to client at {client_address}")
        
        # Communication loop
        while True:
            # Receive message from client
            client_message = client_socket.recv(1024).decode()

            # Display the client's message
            print(f"Message from client: {client_message}")

            # If the client sends "Good Bye", terminate the connection
            if client_message.lower() == "good bye":
                print("Client has said Good Bye. Closing connection.")
                break

            # Server replies to the client
            server_response = input("Enter reply to client: ")
            client_socket.send(server_response.encode())

    except Exception as e:
        print(f"Error: {e}")

    finally:
        # Ensure the sockets are properly closed even if an exception occurs
        client_socket.close()
        print("Server connection closed.")




def start_server():
    # Create TCP/IP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind the socket to the server's address and port
    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print(f"server listening on {HOST}:{PORT}")

    while True:
        a,b=server_socket.accept()
        thread= threading.Thread(target=handle_Client, args=(a,b))
        thread.start()

if __name__ == "__main__":
    start_server()
