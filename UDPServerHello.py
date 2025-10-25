from socket import *
serverPort = 12000
serversocket = socket(AF_INET, SOCK_DGRAM) #creates UDP welcome socket
serversocket.bind(('', serverPort))
print('the server is ready to recieve')
while True:
    message, clientaddress = serversocket.recvfrom(2048)
    modifiedMessage = message.decode().upper()
    serversocket.sendto(modifiedMessage.encode(), clientaddress)