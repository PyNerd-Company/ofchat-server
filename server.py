import socket, threading, datetime

server = socket.socket()
server.bind(('0.0.0.0', 8080))
server.listen(10)
clients = {}

def handle(c , addr):
    name = c.recv(100).decode()
    clients[c] = name
    c.send(f"أهلاً {name}!".encode())
    for client in clients: 
        if client != c: client.send(f"🔔 {name} انضم".encode())
    while True:
        msg = c.recv(1000).decode()
        if not msg: break
        for client in list(clients.keys()):
            if client != c: 
                try: client.send(f"{name}: {msg}".encode())
                except: del clients[client]
    if c in clients:
        del clients[c]
        for client in clients: client.send(f"🔴 {name} غادر".encode())
    c.close()

while True:
    client , addr = server.accept()
    threading.Thread(target = handle , args = (client , addr) , daemon = True).start()
