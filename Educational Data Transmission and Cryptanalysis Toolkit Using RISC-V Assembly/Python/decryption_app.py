
from pathlib import Path
from rars_bridge import run_assembly

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "Tests" / "decrypt_input.bin"
OUTPUT_FILE = PROJECT_ROOT / "Tests" / "decrypted_output.bin"

MAX_MESSAGE_SIZE = 1024 * 1024


def main():

    try:
        key_text = input("Enter encryption key (hex): ")
        key = int(key_text, 16)

        if key < 0 or key > 65535:
            print("Key must be between 0000 and FFFF.")
            return

        ciphertext_text = input("Enter ciphertext (hex bytes): ")

        ciphertext = bytes.fromhex(ciphertext_text)

        if len(ciphertext) == 0:
            print("Ciphertext cannot be empty.")
            return

        if len(ciphertext) > MAX_MESSAGE_SIZE:
            print("Ciphertext exceeds the 1 MB limit.")
            return

        key_bytes = key.to_bytes(2, byteorder="big")

        INPUT_FILE.write_bytes(key_bytes + ciphertext)

        if OUTPUT_FILE.exists():
            OUTPUT_FILE.unlink()

        print("\nRunning RISC-V decryption...")

        output = run_assembly("Assembly/decrypt_dynamic.asm")

        print(output)

        if not OUTPUT_FILE.exists():
            raise RuntimeError("Decrypted output file was not created.")

        plaintext_bytes = OUTPUT_FILE.read_bytes()

        if len(plaintext_bytes) != len(ciphertext):
            raise RuntimeError("Decrypted message length is incorrect.")

        plaintext = plaintext_bytes.decode("utf-8")

        print("Original message:", plaintext)

    except ValueError:
        print("Invalid key or ciphertext. Use hexadecimal values.")

    except (OSError, RuntimeError) as error:
        print("Error:", error)

    except UnicodeDecodeError:
        print("Decryption completed, but the result is not valid UTF-8.")


if __name__ == "__main__":
    main()
