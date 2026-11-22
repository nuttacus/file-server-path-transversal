import socket


def download_file(filename):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect(("127.0.0.1", 8080))

        # Ask the server for the file
        client_socket.sendall(filename.encode("utf-8"))

        # Open a local file in 'wb' to save the data
        save_path = f"download_{filename}"

        # Check the very first chunk to see if its our error code
        first_chunk = client_socket.recv(1024)
        if first_chunk == b"Error:FILE_NOT_FOUND":
            print("Server returned 404: File not found on server.")
            return

        print(f"Downloading data to {save_path}...")

        with open(save_path, "wb") as file:
            # Write the first chunk we already pulled
            file.write(first_chunk)

            # Loop to receive the rest of the chunks
            while True:
                bytes_received = client_socket.recv(1024)
                if not bytes_received:
                    break  # Stream empty, download is complete

                # Write the binary chunks directly to the hard drive
                file.write(bytes_received)

        print("Download successful!")

    except ConnectionRefusedError:
        print("Failed to connect to file server.")
    finally:
        client_socket.close()


if __name__ == "__main__":
    download_file("secret_data.txt")
