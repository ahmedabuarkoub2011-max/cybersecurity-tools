"""Hash craker """
import hashlib
import argparse
import sys

def hasher(string, hashFunction): 
    """This takes string and hash function and hashes the string by the hash function"""
    return hashlib.new(hashFunction, string.encode("utf-8")).hexdigest()
    
def main():
    parser = argparse.ArgumentParser(
        description="Hash cracker: enter hash function, hash, and wordlist"
    )
    
    parser.add_argument(
        "-H", "--Hash",
        type=str,
        required=True,
        help="Enter a hash"
    )
        
    parser.add_argument(
        "-w", "--wordlist",
        type=str,
        required=True,
        help="Path to your wordlist"
    )    
        
    parser.add_argument(
        "-a", "--algorithm",
        type=str.lower,  
        choices=["md5", "sha1", "sha256", "sha512"],
        default="sha256",
        help="Hash algorithm to use (default: sha256)"
    )

    args = parser.parse_args()
    target_hash = args.Hash.strip().lower()

    try:
        with open(args.wordlist, 'r', encoding="utf-8", errors="ignore") as file:
            
            payloads = [line.strip() for line in file if line.strip()]
            
            for payload in payloads:
                if hasher(payload, args.algorithm) == target_hash:
                    print(f"[+] Cracked! Plaintext: {payload}")
                    return
            print("[-] Not found")
            
    except FileNotFoundError:
        print(f"\n[-] Error: Wordlist file '{args.wordlist}' not found.", file=sys.stderr)
    except KeyboardInterrupt:
        print("\n[-] Scan cancelled by user.")

if __name__ == "__main__":
    main()
