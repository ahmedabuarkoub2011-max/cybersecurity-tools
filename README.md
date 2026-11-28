# Cybersecurity Tools

A collection of lightweight, command-line security tools built entirely with Python's standard library (**zero external dependencies**).

## Tools Included

### 1. Multithreaded TCP Port Scanner (`port_scanner.py`)
Scans a target host across a specified range of TCP ports using `socket` and `ThreadPoolExecutor`, automatically resolving common service names.

**Usage:**
```bash
python port_scanner.py -i <TARGET_IP> -p <MAX_PORT>
```

**Example:**
```bash
python port_scanner.py -i 127.0.0.1 -p 1000
```

**Sample Output:**
```text
[*] Starting scan on host: 127.0.0.1
[*] Scanning ports from 1 up to 1000...

Port    22 | OPEN   | Service: ssh
Port    80 | OPEN   | Service: http
Port   443 | CLOSED | Service: https
```

---

### 2. Multithreaded Web Directory Fuzzer (`web_fuzzer.py`)
Discovers hidden endpoints and directories by replacing the `FUZZ` keyword in a target URL with payloads from a wordlist using concurrent HTTP requests.

**Usage:**
```bash
python web_fuzzer.py -u <TARGET_URL_WITH_FUZZ> -w <PATH_TO_WORDLIST>
```

**Example:**
```bash
python web_fuzzer.py -u http://example.com -w wordlist.txt
```

**Sample Output:**
```text
[+] Starting zero-dependency fuzzing: http://example.com
[+] ------------------------------------------ [+]
 Payload              | Status Code
[+] ------------------------------------------ [+]
 admin                | 403       
 login                | 200       
 dashboard            | 302       
```

---

### 3. Dictionary Hash Cracker (`hash_cracker.py`)
Performs dictionary attacks against cryptographic hashes (`MD5`, `SHA-1`, `SHA-256`, and `SHA-512`) using Python's built-in `hashlib` module.

**Usage:**
```bash
python hash_cracker.py -H <TARGET_HASH> -w <PATH_TO_WORDLIST> -a <ALGORITHM>
```

**Example:**
```bash
python hash_cracker.py -H 482c811da5d5b4bc6d497ffa98491e38 -w wordlist.txt -a md5
```

**Sample Output:**
```text
[+] Cracked! Plaintext: password123
```

## Requirements
* **Python 3.7+**
* No external libraries or `pip install` required.

## Disclaimer
These tools are created for **educational purposes and authorized security testing only**. Do not scan, fuzz, or test systems without explicit permission from the owner.
