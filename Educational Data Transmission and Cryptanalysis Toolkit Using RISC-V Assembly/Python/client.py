
import socket
import struct
from pathlib import Path

from rars_bridge import run_assembly

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = PROJECT_ROOT / "Tests"

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5000
MAX_MESSAGE_SIZE = 1024 * 1024


def encrypt_message(message, key):
    input_file = TESTS_DIR / "input.bin"
    output_file = TESTS_DIR / "output.bin"

    plaintext = message.encode("utf-8")

    if not plaintext or len(plaintext) > MAX_MESSAGE_SIZE:
        raise ValueError("Message must contain 1 byte to 1 MiB.")

    key_bytes = key.to_bytes(2, byteorder="big")
    input_file.write_bytes(key_bytes + plaintext)

    if output_file.exists():
        output_file.unlink()

    run_assembly("Assembly/encrypt_dynamic.asm")

    if not output_file.exists():
        raise RuntimeError("RISC-V did not create the encrypted output file.")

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

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((SERVER_HOST, SERVER_PORT))

            print("\nConnected to server!")
            print("Type 'exit' to disconnect.\n")

            while True:
                message = input("Enter message: ")

                if message.lower() == "exit":
                    print("Disconnecting...")
                    break

                try:
                    ciphertext = encrypt_message(message, key)

                    header = struct.pack("!I", len(ciphertext))
                    client.sendall(header + ciphertext)

                    print("Message encrypted and sent successfully!\n")

                except Exception as error:
                    print("Error:", error)
                    break

    except ConnectionRefusedError:
        print("Could not connect. Make sure the server is running.")

    except Exception as error:
        print("Connection error:", error)


if __name__ == "__main__":
    main()
