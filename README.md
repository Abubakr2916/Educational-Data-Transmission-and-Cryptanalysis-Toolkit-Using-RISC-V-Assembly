# Educational Feistel Byte Cipher and Exhaustive Key Search in RISC-V Assembly

**Course:** CSC-241 — Computer Organization & Assembly Language (Fall/Semester 3, 2026)  
**Institution:** Department of Computer Science, Namal University Mianwali  
**Team Members:**
* Muhammad Abubakar (`NUM-BSCS-2025-28`)
* Muhammad Atif (`NUM-BSCS-2025-31`)
* Talha Nawaz (`NUM-BSCS-2025-58`)

> **Disclaimer:** This cipher is strictly educational and designed to demonstrate low-level RV32I processor execution, bit manipulation, and cryptanalysis concepts. It is not intended for production security.

---

## Overview

This toolkit implements a custom **4-round, 8-bit Feistel-style block cipher** and an **exhaustive 16-bit key-search engine** directly in **RISC-V (RV32I) Assembly** running on **RARS 1.6**, paired with a lightweight **Python** orchestration and TCP socket transmission layer:

1. **Python Application & Networking Layer (`Python/`):** Validates user plaintext (`1` to `1,048,576` bytes) and 16-bit hex keys (`0x0000`–`0xFFFF`), serializes `[2-byte big-endian key][payload]` binary files, invokes RARS 1.6 in headless mode (`rars_bridge.py`), and transfers length-prefixed ciphertext frames over TCP sockets (`client.py` / `server.py`).
2. **RISC-V Assembly Cryptographic Core (`Assembly/`):** Performs nibble extraction, 16-entry S-box lookups (`lbu`), on-the-fly register round-key extraction (`srli`/`slli` + `andi 15`), and Feistel XOR transformations using frameless leaf procedures (`0` bytes stack overhead).
3. **Exhaustive Key Search (`Assembly/bruteforce_key_search.asm`):** Iterates through all `65,536` possible 16-bit keys against a known plaintext-ciphertext pair with immediate first-byte mismatch rejection.
4. **Performance Baseline (`Baseline/encrypt_dynamic_baseline.asm`):** Unoptimized stack-spilled and memory-resident round-key implementation used for apples-to-apples RARS instruction-count benchmarking.

---

## Prerequisites & Setup

1. **Java Runtime Environment (JRE 8+)** (required to run RARS 1.6)
2. **Python 3.8+** (uses only standard libraries: `socket`, `struct`, `subprocess`, `pathlib`)
3. **RARS 1.6 Simulator:** Place `rars1_6.jar` inside a `RARS/` directory at the repository root:
   ```text
   RARS/rars1_6.jar
