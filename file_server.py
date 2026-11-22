import socket
import os


def start_file_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(("127.0.0.1", 8080))
    server_socket.listen()
    print("File Transfer Server Listening on port 8080...")

    shared_dir = os.path.realpath(os.path.join(os.path.dirname(__file__), "shared"))
    os.makedirs(shared_dir, exist_ok=True)

    try:
        while True:
            client, addr = server_socket.accept()
            print(f"[+] Client connected: {addr}")

            with client:
                filename = client.recv(1024).decode("utf-8").strip()
                print(f"Client requested: {filename}")

                requested_path = os.path.realpath(os.path.join(shared_dir, filename))
                try:
                    is_in_shared_dir = (
                        os.path.commonpath([shared_dir, requested_path]) == shared_dir
                    )
                except ValueError:
                    is_in_shared_dir = False

                if is_in_shared_dir and os.path.isfile(requested_path):
                    print("File found. Beginning transmission...")

                    with open(requested_path, "rb") as file:
                        while True:
                            bytes_read = file.read(1024)
                            if not bytes_read:
                                break

                            client.sendall(bytes_read)

                    print("Transmission complete.")
                else:
                    print("File not found.")
                    client.sendall(b"Error:FILE_NOT_FOUND")

    except KeyboardInterrupt:
        print("Shutting Down.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    start_file_server()
