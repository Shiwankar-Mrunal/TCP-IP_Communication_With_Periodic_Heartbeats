# Internet Control Message Protocol (ICMP)
* The protocol is at the network layer.
* It is mostly utilized on network equipment like routers. 
* utilized for error handling at the network layer.

* Since IP does not have an inbuilt mechanism for sending error and control messages. It depends on Internet Control Message Protocol(ICMP) to provide error control

# What is ICMP?

* ICMP is used for reporting errors and management queries. 

* It is a supporting protocol and is used by network devices like **routers** for sending error messages and operations information.

* when a message is sent to its intended recipient
* It may be intercepted along the route from the sender.
* The sender may believe that the communication has reached its destination if no one reports the problem. 
* If a middleman reports the mistake, ICMP helps in notifying the sender about the issue.
* For example, if a message can't reach its destination, if there's network congestion, or if packets are lost, ICMP sends back feedback about these issues. This feedback is essential for diagnosing and fixing network problems, making sure that communication can be adjusted or rerouted to keep everything running smoothly.

# Uses of ICMP
* Traceroute:  
traceroute is performed to check network issues before data transfer. 

* Ping:
it is used to measure the time taken by data to reach the destination and return to the source, these replies are known as echo-replies messages.