
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RARS_JAR = PROJECT_ROOT / "RARS" / "rars1_6.jar"

ASSEMBLY_FOLDER = PROJECT_ROOT / "Assembly"


def run_assembly(assembly_file, timeout=30):

    if not RARS_JAR.exists():
        raise FileNotFoundError(
            f"RARS JAR not found: {RARS_JAR}"
        )

    assembly_path = Path(assembly_file)

    if not assembly_path.is_absolute():
        assembly_path = PROJECT_ROOT / assembly_path

    if not assembly_path.exists():
        raise FileNotFoundError(
            f"Assembly file not found: {assembly_path}"
        )

    if assembly_path.suffix.lower() != ".asm":
        raise ValueError("File must have .asm extension")

    command = [
        "java",
        "-jar",
        str(RARS_JAR),
        "nc",
        "me",
        str(assembly_path)
    ]

    try:
        result = subprocess.run(
            command,
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace"
        )

    except subprocess.TimeoutExpired:
        raise RuntimeError(
            f"Assembly execution exceeded {timeout} seconds"
        )

    except FileNotFoundError:
        raise RuntimeError(
            "Java was not found. Make sure Java is installed "
            "and available in PATH."
        )

    if result.returncode != 0:
        raise RuntimeError(
            "RARS execution failed:\n" + result.stderr
        )

    return result.stdout.strip()


def main():

    if len(sys.argv) != 2:
        print(
            "Usage: python Python/rars_bridge.py "
            "Assembly/bruteforce_key_search.asm"
        )
        return

    try:
        output = run_assembly(sys.argv[1])
        print(output)

    except (FileNotFoundError, ValueError, RuntimeError) as error:
        print(f"Error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
