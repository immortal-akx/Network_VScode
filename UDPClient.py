from socket import *
serverName = 'localhost'
sevrerPort = 12000 
clientSocker = socket(AF_INET, SOCK_DGRAM)
message = input('Input lowercase sentence:')
clientSocker.sendto(message.encode(), (serverName, sevrerPort))
modifiedMessage, serverAddress = clientSocker.recvfrom(2048)
print(modifiedMessage.decode())
clientSocker.close() 