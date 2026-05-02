import socket

HOST = "127.0.0.1"
PORT = 65432

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Waiting for client...")
conn, addr = server.accept()
print(f"Connected to {addr}")

def recv_all(sock, length):
    data = b""
    while len(data) < length:
        packet = sock.recv(1024)
        if not packet:
            break
        data += packet
    return data

with conn:
    while True:
        command = input("Enter command: ")

        if command.lower() == "exit":
            conn.sendall(b"exit")
            break

        conn.sendall(command.encode())

        # Receive length first
        raw_length = conn.recv(4)
        if not raw_length:
            break

        length = int.from_bytes(raw_length, "big")

        # Receive full output
        result = recv_all(conn, length)

        print("\nClient output:\n")
        print(result.decode(errors="ignore"))