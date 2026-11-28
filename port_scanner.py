"""Port scanner w/ multi threading in python"""
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor
from functools import partial

def valid_port(value):
    """Makes sure the inputed port is a valid tcp port number"""
    try:
        port = int(value)
        if port < 1 or port > 65535:
            raise argparse.ArgumentTypeError(f"Port {value} is out of range (1-65535)")
        return port
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' is not a valid integer port number")

def check_port(ip, port, timeout=0.5):
    """Sends a tcp handshake; returns true if open"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            #uses connect_ex() to get an error not an exception
            result = sock.connect_ex((ip, port))
            return result == 0
    except OSError:
        return False

def get_service_name(port):
    """Get the typical service name for the port"""
    try:
        #uses getservbyport to clealy get the service
        return socket.getservbyport(port, "tcp")
    except (OSError, OverflowError):
        return "unknown"

def main():
    
    parser = argparse.ArgumentParser(
        description="A simple single-port or port-range network scanner."
    )
    
    #To parse ip
    parser.add_argument(
        "-i", "--ip",
        type=str,
        required=True,
        help="The target IP address to scan"
    )
    
    parser.add_argument(
        "-p", "--port",
        type=valid_port,
        default=80,
        help="The single port or upper boundary port to scan (default: 80)"
    )

    args = parser.parse_args()

    print(f"\n[*] Starting scan on host: {args.ip}")
    print(f"[*] Scanning ports from 1 up to {args.port}...\n")

    ports = range(1, args.port + 1)
    #Pre-fill the target ip for executor.map
    scan_worker = partial(check_port, args.ip)

    #Caps at 100 threads to balance speed and memory
    with ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(scan_worker, ports)
        
        #Shorter by using zip to connect the results from port and is_open
        for port, is_open in zip(ports, results):
            service = get_service_name(port)
            if is_open:
                print(f"Port {port:5} | OPEN   | Service: {service}")
            else:
                print(f"Port {port:5} | CLOSED | Service: {service}")

if __name__ == "__main__":
    main()
    
