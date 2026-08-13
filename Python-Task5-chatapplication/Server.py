import socket
import threading

HOST = '0.0.0.0'
PORT = 5050
LIMIT = 10
active_clients = []

def listen_from_message(client, username):
    while True:
        try:
            message = client.recv(2048).decode('utf-8')
            if message:
                final_msg = username + '~' + message
                sending_message_to_all(final_msg)
            else:
                print(f"Message from {username} is empty")
        except Exception as e:
            print(f"Client {username} disconnected: {e}")
            active_clients[:] = [(u, c) for u, c in active_clients if c != client]
            client.close()
            break

def send_message_to_client(client, message):
    client.sendall(message.encode())

def sending_message_to_all(message):
    for user in active_clients:
        send_message_to_client(user[1], message)

def client_handler(client):
    while True:
        username = client.recv(2048).decode('utf-8')
        if username:
            active_clients.append((username, client))
            prompt_message = "CHATBOT~" + f"{username} joined the chat"
            sending_message_to_all(prompt_message)
            break
        else:
            print("Username invalid or empty")

    threading.Thread(target=listen_from_message, args=(client, username,)).start()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # avoids "port in use" on restart
    try:
        server.bind((HOST, PORT))
        print(f"Server listening on {HOST}:{PORT}")
    except Exception as e:
        print(f"Unable to bind: {e}")
        server.close()
        return

    server.listen(LIMIT)
    while True:
        client, address = server.accept()
        print(f"Connected: {address[0]}:{address[1]}")
        threading.Thread(target=client_handler, args=(client,)).start()

if __name__ == '__main__':
    main()