# Cybersecurity Tools

A growing collection of lightweight, command-line security tools built entirely with Python's standard library (**zero external dependencies**).

## Repository Structure

* **[`red team project/`](<./red team project/>)** — Offensive reconnaissance, web fuzzing, and cryptography tools:
  * **TCP Port Scanner (`port_scanner.py`):** Multithreaded port scanner with automatic service detection.
  * **Web Directory Fuzzer (`web_fuzzer.py`):** Concurrent URL endpoint and directory discovery tool.
  * **Dictionary Hash Cracker (`hash_cracker.py`):** Wordlist-based hash cracker supporting MD5, SHA-1, SHA-256, and SHA-512.
* **`blue team project/`** *(Coming Soon)* — Defensive log analysis, file integrity monitoring, and threat detection scripts.

## Requirements
* **Python 3.7+**
* No external packages or `pip install` required.

## Disclaimer
All tools in this repository are developed for **educational purposes and authorized security testing only**. Never scan, fuzz, or test systems without explicit permission from the owner.
