"""A fuzzer that uses FUZZ as a place holder for the url section that changes w/ multi-threading"""
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse
import urllib.request
import urllib.error

def fuzzing_valid_url(url):
    """Checks if the url is valid by if it has http(s) FUZZ and url format"""
    try:
        parsed = urlparse(url)
        #To check if it has Fuzz to replace it
        if parsed.scheme in ('http', 'https') and parsed.netloc and "FUZZ" in url:
            return url
    except Exception:
        pass
    
    raise argparse.ArgumentTypeError(
        f"'{url}' is not a valid fuzzing URL. Expected e.g., https://example.com"
    )

def send_request(url):
    """sends http request and outputs the status code"""
    try:
        with urllib.request.urlopen(url, timeout=3.0) as response:
            return response.status
            
    except urllib.error.HTTPError as e:
        return e.code
        
    except urllib.error.URLError:
        return 0
    except Exception:
        return 0
    
def main():
    parser = argparse.ArgumentParser(
        description="A zero-dependency web fuzzer using built-in Python tools."
    )
    
    parser.add_argument(
        "-u", "--url",
        type=fuzzing_valid_url,
        required=True,
        help="Target URL with the 'FUZZ' keyword"
    )
    
    parser.add_argument(
        "-w", "--wordlist",
        type=str,
        required=True,
        help="Path to your wordlist"
    )
    
    args = parser.parse_args()

    print(f"\n[+] Starting zero-dependency fuzzing: {args.url}")
    print("[+] ------------------------------------------ [+]")
    print(f" {'Payload':<20} | {'Status Code':<10}")
    print("[+] ------------------------------------------ [+]")

    try:
        with open(args.wordlist, 'r', encoding="utf-8", errors="ignore") as file:
            # Read and clean non-empty payloads from the wordlist
            payloads = [line.strip() for line in file if line.strip()]

        # Build the target URLs lazily so RAM stays low
        target_urls = (args.url.replace("FUZZ", payload) for payload in payloads)
        
        #Max at 20 to balance speed and memory
        with ThreadPoolExecutor(max_workers=20) as executor:
            status_codes = executor.map(send_request, target_urls)

            for cleanLine, status_code in zip(payloads, status_codes):
                print(f" {cleanLine:<20} | {status_code:<10}")

    except FileNotFoundError:
        print(f"\n[-] Error: Wordlist file '{args.wordlist}' not found.", file=sys.stderr)
    except KeyboardInterrupt:
        print("\n[-] Scan cancelled by user.")

if __name__ == "__main__":
    main()
