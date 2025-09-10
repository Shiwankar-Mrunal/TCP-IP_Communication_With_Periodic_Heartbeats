#  1. Create Virtual machine

* Select Subscription
* create resource group
* Virtual machine name
* Region 
* Availability Zone
* Username
* Password
* Virtual Network
* subnet


# 2. Check Network Setting and Configuration

> Edit Inbound Rule

![alt text](image-3.png)

* create port rule
* add port no 3389
* protocol must be any 
* give any name to that rule

# 3. Go to overview option

* tap on connet
* Download RDP file
* click open file, keep
* tap on connect
* Enter password given to VM
* Virtual machine will be launched

# 4. Check For TCP Connection

* Open powershell on local computer 

##  1. TCP Connection Establishment
* Enter Below Command :
> Test-NetConnection 132.220.216.207 -Port 3389

* Output will be

![alt text](image.png)

## 2. Ping Command

* Enter Below Command :

> ping 132.220.216.207

* Output will be

![alt text](image-2.png)

# 5. Why Ping doesn’t work?? 

> Even though the VMs are connected and TCP communication works, ICMP (Internet Control Message Protocol) which is what the ping command uses, is blocked by default in Azure.

``` Reason for Failing  ping command  ```

**1.Azure Network Security Groups (NSGs) by default do not allow inbound ICMP traffic.**


* Unlike TCP/UDP, ICMP is considered a lower-priority protocol, and it's often disabled to reduce unnecessary network noise or to protect against certain attacks (like ping floods) because 3389 is a public port and any one can ping if IP address is known. The alternative to try is change wifi network but it still fails to ping.

**2.Premium Account**

* Even if we are able to add ICMP in the network settings, the OS firewall will still block ICMP, so it also needs to be allowed there. These settings are by default allowed in Premium Account because it acts as a private service for the service, which is definitely costly. As of now just connecting two Vms and testing connectio
 







