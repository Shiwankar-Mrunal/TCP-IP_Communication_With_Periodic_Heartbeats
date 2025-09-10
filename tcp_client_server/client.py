import socket

def start_client():
    try:
        # Create TCP/IP socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Connect to the server (localhost, port 12345)
        client_socket.connect(('localhost', 12345))

        while True:
            # Send message to server
            message = input("Enter message to send to server: ")

            # If the client sends "Good Bye", exit the loop
            if message.lower() == "good bye":
                client_socket.send(message.encode())  # Send "Good Bye"
                print("Good Bye! Closing connectexion.")
                break  # Exit the loop

            # Send message to the server
            client_socket.send(message.encode())

            # Receive reply from server
            server_response = client_socket.recv(1024).decode()

            if server_response:
                print(f"Reply from server: {server_response}")
            # else:
            #     print("No reply from server.")

        # Close the socket after communication ends
        client_socket.close()

    except Exception as e:
        print(f"Error: {e}")
        if client_socket:
            client_socket.close()

if __name__ == "__main__":
    start_client()
