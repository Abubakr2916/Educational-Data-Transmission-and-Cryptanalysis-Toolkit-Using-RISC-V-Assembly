
from pathlib import Path
from rars_bridge import run_assembly

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "Tests" / "input.bin"
OUTPUT_FILE = PROJECT_ROOT / "Tests" / "output.bin"

MAX_MESSAGE_SIZE = 1024 * 1024


def main():

    message = input("Enter your message: ")

    try:
        key_text = input("Enter encryption key (hex): ")
        key = int(key_text, 16)

        if key < 0 or key > 65535:
            print("Key must be between 0000 and FFFF.")
            return

        message_bytes = message.encode("utf-8")

        if len(message_bytes) == 0:
            print("Message cannot be empty.")
            return

        if len(message_bytes) > MAX_MESSAGE_SIZE:
            print("Message exceeds the 1 MB limit.")
            return

        key_bytes = key.to_bytes(2, byteorder="big")

        input_data = key_bytes + message_bytes

        INPUT_FILE.write_bytes(input_data)

        if OUTPUT_FILE.exists():
            OUTPUT_FILE.unlink()

        print("\nRunning RISC-V encryption...")

        output = run_assembly("Assembly/encrypt_dynamic.asm")

        print(output)

        if not OUTPUT_FILE.exists():
            raise RuntimeError("Ciphertext output file was not created.")

        ciphertext = OUTPUT_FILE.read_bytes()

        if len(ciphertext) != len(message_bytes):
            raise RuntimeError("Ciphertext length does not match plaintext length.")

        print("Ciphertext (decimal):", list(ciphertext))
        print("Ciphertext (hex):", ciphertext.hex(" ").upper())

    except ValueError:
        print("Invalid key. Enter a hexadecimal value such as 1234.")

    except (OSError, RuntimeError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
