#  Python Socket Library

* socket(): Creates a new socket.
* bind(): Associates the socket to a specific address and port.
* listen(): Starts listening for incoming connections on the socket.
* accept(): Accepts a connection from a client and returns a new socket for communication.
* connect(): Establishes a connection to a remote   server.
* send(): Sends data through the socket.
* recv(): Receives data from the socket.
* close(): Closes the socket connection.

## Creating socket server in Python

> 1. import socket

* The code imports the socket module, which provides low-level networking interfaces in Python.

> 2. def run_server():   

* This code defines a function in Python named run_server().

* The function currently does not accept any arguments.

> 3. Instantiating socket object

* As a next step, in run_server, create a socket object using the socket.socket() function.

> 4. Instantiating socket object

>  1. Create a socket object 
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

 * socket.AF_INET ---->  IP address family for IPv4 
*  AF_INET6 ------> IPv6 family

*  and AF_UNIX -----> Unix-sockets

> 2. Second argument (socket.SOCK_STREAM) ------->
 using a TCP socket.

* socket.SOCK_DGRAM --------> UDP socket 

> 5. Binding server socket to IP address and port

      server_ip = "127.0.0.1" port = 8000

*   bind the socket to a specific address and port
    server.bind((server_ip, port))

> 6. Listening for incoming connections

*  listen for incoming connections
    server.listen(0)
    print(f"Listening on {server_ip}:{port}")

    
The first line of code converts the string "accepted" to bytes using the utf-8 encoding.

The converted string is stored in the variable 'response'.

The last line sends the byte-encoded 'response' to the client through the 'client_socket' object.

> 7. Accepting incoming connections

##  accept incoming connections
    client_socket, client_address = server.accept()
    print(f"Accepted connection from {client_address[0]}:{client_address[1]}")


# accept incoming connections
    client_socket, client_address = server.accept()
    print(f"Accepted connection from {client_address[0]}:{client_address[1]}")
