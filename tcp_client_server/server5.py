

# import socket
# import os
# import threading

# # Destination folder (make sure this is a directory, not a file)
# destination_folder = "/root/test_server"

# # Ensure the destination folder exists
# os.makedirs(destination_folder, exist_ok=True)

# # Server settings
# HOST = '127.0.0.1'
# PORT = 5001

# # Function to handle file reception from a single client
# def handle_client(conn, addr):
#     print(f" Connected by {addr}")

#     try:
#         # Receive filename from the client
#         filename = conn.recv(1024).decode()

#         conn.send(b'ACK')  # Send acknowledgment

#         # Define full path for saving the file
#         destination_path = os.path.join(destination_folder, filename)

#         # Receive and write file data
#         with open(destination_path, 'wb') as f:
#             while True:
#                 data = conn.recv(1024)
#                 if not data:
#                     break
#                 f.write(data)

#         print(f" File saved as {destination_path} from {addr}")


#     finally:
#         conn.close()
#         print(f"[-] Connection with {addr} closed.")

# # Main server function
# def start_server():
#     server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     server_socket.bind((HOST, PORT))
#     server_socket.listen(5)
#     print(f" Server listening on {HOST}:{PORT}...")

#     try:
#         while True:
#             conn, addr = server_socket.accept()
#             client_thread = threading.Thread(target=handle_client, args=(conn, addr))
#             client_thread.start()

#     except KeyboardInterrupt:
#         print("\n Server shutting down...")

#     finally:
#         server_socket.close()
#         print(" Server socket closed.")

# if __name__ == "__main__":
#     start_server()



import socket
import os
import threading

# Ask user to enter destination folder
destination_folder = input("Enter the destination folder to save incoming files: ").strip()

# Ensure the destination folder exists
os.makedirs(destination_folder, exist_ok=True)

# Server settings
HOST = '127.0.0.1'
PORT = 5001

# Function to handle file reception from a single client
def handle_client(conn, addr):
    print(f" Connected by {addr}")

    try:
        # Receive filename from the client
        filename = conn.recv(1024).decode()

        conn.send(b'ACK')  # Send acknowledgment

        # Define full path for saving the file
        destination_path = os.path.join(destination_folder, filename)

        # Receive and write file data
        with open(destination_path, 'wb') as f:
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                f.write(data)

        print(f" File saved as '{destination_path}' from {addr}")

    finally:
        conn.close()
        print(f" Connection with {addr} closed.")

# Main server function
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f" Server listening on {HOST}:{PORT}...")

    try:
        while True:
            conn, addr = server_socket.accept()
            client_thread = threading.Thread(target=handle_client, args=(conn, addr))
            client_thread.start()

    except KeyboardInterrupt:
        print("\n Server shutting down...")

    finally:
        server_socket.close()
        print(" Server socket closed.")

if __name__ == "__main__":
    start_server()



























































# import socket
# import os

# # Destination folder (make sure this is a directory, not a file)
# destination_folder = "/root/test_server"

# # Create the server socket
# server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# server_socket.bind(('127.0.0.1', 5001))
# server_socket.listen(2)

# print("Server listening...")
# conn, addr = server_socket.accept()
# print(f"Connected by {addr}")

# # Receive filename from the client
# filename = conn.recv(1024).decode()
# conn.send(b'ACK')  # Send acknowledgment back to the client

# # Ensure the destination folder exists
# if not os.path.exists(destination_folder):
#     os.makedirs(destination_folder)

# # Save the file at the destination
# destination_path = os.path.join(destination_folder, filename)  # Save the file in the folder
# with open(destination_path, 'wb') as f:
#     while True:
#         data = conn.recv(1024)
#         if not data:
#             break
#         f.write(data)

# print(f"File saved as {destination_path}")
# conn.close()


# /////////////////////////////////////////////////////////////////////////////////////////////

# import socket
# import os
# import threading

# # Destination folder (make sure this is a directory, not a file)
# destination_folder = "/root/test_server"

# # Ensure the destination folder exists
# # os.makedirs(destination_folder, exist_ok=True)

# # Server settings
# HOST = '127.0.0.1'
# PORT = 5001

# # Function to handle file reception from a single client
# def handle_client(conn, addr):
#     print(f" Connected by {addr}")

#     try:
#         # Receive filename from the client
#         filename = conn.recv(1024).decode()
#         # if not filename:
#         #     print(f"[-] No filename received from {addr}")
#         #     return

#         conn.send(b'ACK')  # Send acknowledgment

#         # Define full path for saving the file
#         destination_path = os.path.join(destination_folder, filename)

#         # Receive and write file data
#         with open(destination_path, 'wb') as f:
#             while True:
#                 data = conn.recv(1024)
#                 if not data:
#                     break
#                 f.write(data)

#         print(f" File saved as {destination_path} from {addr}")

#     # except Exception as e:
#     #     print(f"[!] Error with {addr}: {e}")

#     finally:
#         conn.close()
#         print(f"[-] Connection with {addr} closed.")

# # Main server function
# def start_server():
#     server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     server_socket.bind((HOST, PORT))
#     server_socket.listen(5)
#     print(f" Server listening on {HOST}:{PORT}...")

#     try:
#         while True:
#             conn, addr = server_socket.accept()
#             client_thread = threading.Thread(target=handle_client, args=(conn, addr))
#             client_thread.start()

#     # except KeyboardInterrupt:
#     #     print("\n Server shutting down...")

#     finally:
#         server_socket.close()
#         print(" Server socket closed.")

# if __name__ == "__main__":
#     start_server()


