# import socket
# import os

# # File to send
# file_path = "/root/test_client/Second_Project.txt"
# server_ip = '127.0.0.1'
# server_port = 5001

# # Create socket
# client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# client_socket.connect((server_ip, server_port))

# # Send filename
# filename = os.path.basename(file_path)
# client_socket.send(filename.encode())

# # Wait for acknowledgment
# client_socket.recv(1024)

# # Send file data
# with open(file_path, 'rb') as f:
#     while True:
#         bytes_read = f.read(1024)
#         if not bytes_read:
#             break
#         client_socket.sendall(bytes_read)

# client_socket.close()


# import socket
# import os

# def start_client():
#     # Get user input for file and server details
#     file_path = input("Enter the full path of the file to send: ").strip()
    
#     # Check if the file exists
#     if not os.path.isfile(file_path):
#         print(" File does not exist. Please check the path and try again.")
#         return

#     server_ip = input("Enter the server IP (default is 127.0.0.1): ").strip() or '127.0.0.1'
#     port_input = input("Enter the server port (default is 5001): ").strip()
#     server_port = int(port_input) if port_input else 5001

#     try:
#         # Create socket and connect to server
#         client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#         client_socket.connect((server_ip, server_port))
#         print(f" Connected to server at {server_ip}:{server_port}")

#         # Send filename
#         filename = os.path.basename(file_path)
#         client_socket.send(filename.encode())

#         # Wait for ACK
#         ack = client_socket.recv(1024)
#         if ack != b'ACK':
#             print(" Failed to receive ACK from server. Aborting.")
#             client_socket.close()
#             return

#         # Send file content
#         with open(file_path, 'rb') as f:
#             while True:
#                 bytes_read = f.read(1024)
#                 if not bytes_read:
#                     break
#                 client_socket.sendall(bytes_read)

#         print(f"✅ File '{filename}' sent successfully.")

#     except Exception as e:
#         print(f" Error: {e}")

#     finally:
#         client_socket.close()
#         print("🔌 Connection closed.")

# if __name__ == "__main__":
#     start_client()


import socket
import os

def start_client():
    # Get user input for file path only
    file_path = input("Enter the full path of the file to send: ").strip()
    
    # Check if the file exists
    if not os.path.isfile(file_path):
        print("File does not exist. Please check the path and try again.")
        return

    # Hardcoded server IP and port
    server_ip = '127.0.0.1'
    server_port = 5001

    try:
        # Create socket and connect to server
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((server_ip, server_port))
        print(f"Connected to server at {server_ip}:{server_port}")

        # Send filename
        filename = os.path.basename(file_path)
        client_socket.send(filename.encode())

        # Wait for ACK
        ack = client_socket.recv(1024)
        if ack != b'ACK':
            print(" Failed to receive ACK from server. Aborting.")
            return

        # Send file content
        with open(file_path, 'rb') as f:
            while True:
                bytes_read = f.read(1024)
                if not bytes_read:
                    break
                client_socket.sendall(bytes_read)

        print(f"✅ File '{filename}' sent successfully.")

    except Exception as e:
        print(f" Error: {e}")

    finally:
        client_socket.close()
        print(" Connection closed.")

if __name__ == "__main__":
    start_client()
