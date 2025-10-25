from socket import *
ServerName = '127.0.0.1' 
serverPort = 12000
clientsocket = socket(AF_INET, SOCK_DGRAM) #create UDP socket for server, remote port 12000
message = input('input lowercase sentence:')
clientsocket.sendto(message.encode(),(ServerName, serverPort))
modifiedMessage, serveraddress = clientsocket.recvfrom(2048) # No need to attach server name, port
print(modifiedMessage.decode())
clientsocket.close()