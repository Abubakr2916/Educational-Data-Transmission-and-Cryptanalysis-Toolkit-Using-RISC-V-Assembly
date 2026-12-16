
import socket
import struct
from pathlib import Path

from rars_bridge import run_assembly

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = PROJECT_ROOT / "Tests"

HOST = "0.0.0.0"
PORT = 5000
MAX_MESSAGE_SIZE = 1024 * 1024


def receive_exact(connection, size):
    data = bytearray()

    while len(data) < size:
        part = connection.recv(size - len(data))

        if not part:
            raise ConnectionError("Connection closed unexpectedly.")

        data.extend(part)

    return bytes(data)


def decrypt_message(ciphertext, key):
    input_file = TESTS_DIR / "decrypt_input.bin"
    output_file = TESTS_DIR / "decrypted_output.bin"

    key_bytes = key.to_bytes(2, byteorder="big")
    input_file.write_bytes(key_bytes + ciphertext)

    if output_file.exists():
        output_file.unlink()

    run_assembly("Assembly/decrypt_dynamic.asm")

    if not output_file.exists():
        raise RuntimeError("RISC-V did not create the decrypted output file.")

    return output_file.read_bytes()


def main():
    print("=== RISC-V Secure Communication Demo ===")

    key_text = input("Enter the shared key in hexadecimal (e.g. 1234): ").strip()

    try:
        key = int(key_text, 16)

        if not 0 <= key <= 65535:
            raise ValueError

    except ValueError:
        print("Invalid key. Enter a hexadecimal value from 0000 to FFFF.")
        return

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)

        print(f"\nServer listening on port {PORT}...")
        print("Waiting for a client...\n")

        connection, address = server.accept()

        with connection:
            print("Connected to:", address)

            while True:
                try:
                    header = receive_exact(connection, 4)
                    message_length = struct.unpack("!I", header)[0]

                    if message_length == 0 or message_length > MAX_MESSAGE_SIZE:
                        raise ValueError("Invalid message size.")

                    ciphertext = receive_exact(connection, message_length)

                    plaintext = decrypt_message(ciphertext, key)

                    print("\nMessage received successfully!")
                    print("Original message:", plaintext.decode("utf-8"))

                except ConnectionError:
                    print("\nClient disconnected.")
                    break

                except Exception as error:
                    print("\nError:", error)
                    break


if __name__ == "__main__":
    main()
