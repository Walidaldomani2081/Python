import socket
server_socket=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("hello world")
# sock_stream for tcp and AF_INET for ipv4 protocol
server_socket.bind(('10.53.225.136', 12344))
server_socket.listen(5)
while True:
    print("Server waiting for connection now !")
    client_socket,addr=server_socket.accept()
    print("client connected from", addr,client_socket)
    while True:
        data = client_socket.recv(1024)
        if not data or data.decode('utf-8')=="END":
            break
        print("recieved from client client: %s", data.decode("utf-8"))
        try:
            client_socket.send(bytes ('Hey client', 'utf-8'))
        except:
            print("Exited by the user")
    client_socket.close()
