# What is a socket?

*A socket is an interface (gate) for communication   between different processes located on the same or different machines.*

> Sockets in the context of networks

* socket is a connection endpoint (traffic destination) which is on one side associated with the host machine's IP address and the port number of the application for which the socket was created, and on the other, it is associated to the IP address and the port of the application running on another machine to which the connection is established. 

> Socket programming

* When we talk about socket programming, we instantiate socket objects in our code and perform operations on them (listen, connect, receive, send etc.). In this context, sockets are simply special objects we create in our program that have special methods for working with network connections and traffic.

> Sockets and client-server communication

sockets related to connections they are ***connection handlers.*** whenever you want to send or receive some data, you initiate a connection which is being initiated through the interface called ***sockets.***

* You are trying to connect to acts as a server and another as a client. 



1. Server serves data to clients
2. client creates a socket using the IP address and port of the server.
3. clients proactively connect and request data from a server.
4. A server listens via a listening socket for new connections.