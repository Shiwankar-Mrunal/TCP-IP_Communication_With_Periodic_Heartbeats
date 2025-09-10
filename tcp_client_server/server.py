# import socket
# import threading

# # HOST =  '127.0.0.1'
# # PORT = 65432

# def start_server():
#     # Create TCP/IP socket
#     server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
#     # Bind the socket to the server's address and port
#     server_socket.bind(('localhost', 12345))
    
#     # Listen for incoming connections (maximum 1 connection in the backlog)
#     server_socket.listen()

#     print("Server is listening on port 12346...")



#     try:
#         # Wait for a client to connect
#         client_socket, client_address = server_socket.accept()
#         print(f"Connected to client at {client_address}")
        
#         # Communication loop
#         while True:
#             # Receive message from client
#             client_message = client_socket.recv(1024).decode()

#             # Display the client's message
#             print(f"Message from client: {client_message}")

#             # If the client sends "Good Bye", terminate the connection
#             if client_message.lower() == "good bye":
#                 print("Client has said Good Bye. Closing connection.")
#                 break

#             # Server replies to the client
#             server_response = input("Enter reply to client: ")
#             client_socket.send(server_response.encode())

#     except Exception as e:
#         print(f"Error: {e}")

#     finally:
#         # Ensure the sockets are properly closed even if an exception occurs
#         client_socket.close()
#         server_socket.close()
#         print("Server connection closed.")

# if __name__ == "__main__":
#     start_server()




import socket
import threading

HOST = 'localhost'
PORT = 12345

# Function to handle each client in a new thread
def handle_client(client_socket, client_address):
    print(f"Connected to client at {client_address}")
    
    try:
        while True:
            # Receive message from client
            client_message = client_socket.recv(1024).decode()
            if not client_message:
                break  # Client disconnected

            print(f"Message from {client_address}: {client_message}")

            # If client says "Good Bye", close connection
            if client_message.lower() == "good bye":
                print(f"Client at {client_address} said Good Bye. Closing connection.")
                break

            # Server sends a reply
            server_response = input(f"Enter reply to {client_address}: ")
            client_socket.send(server_response.encode())

    except Exception as e:
        print(f"Error with client {client_address}: {e}")

    finally:
        client_socket.close()
        print(f"Connection with {client_address} closed.")

# Main server function
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print(f"Server is listening on {HOST}:{PORT}...")

    try:
        while True:
            client_socket, client_address = server_socket.accept()
            # Create a new thread for the connected client
            client_thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
            client_thread.start()

    except KeyboardInterrupt:
        print("\nServer shutting down...")

    finally:
        server_socket.close()
        print("Server socket closed.")

if __name__ == "__main__":
    start_server()