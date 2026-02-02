import hashlib
import time
import os

# Configuration: Path to the file you want to protect
FILE_TO_WATCH = "secret_data.txt"

def calculate_hash(filepath):
    """Generates a SHA-256 hash for a file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            # Read in chunks to handle large files
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def monitor():
    print(f"[*] Initializing Sentinel on: {FILE_TO_WATCH}")
    # Create the baseline
    baseline_hash = calculate_hash(FILE_TO_WATCH)
    
    if baseline_hash is None:
        print("[!] Error: File not found. Create the file first!")
        return

    print("[+] Baseline established. Monitoring...")

    while True:
        time.sleep(5) # Wait 5 seconds
        current_hash = calculate_hash(FILE_TO_WATCH)

        if current_hash != baseline_hash:
            print(f"\n[!!!] ALERT: {FILE_TO_WATCH} HAS BEEN TAMPERED WITH!")
            print(f"Original: {baseline_hash[:10]}...")
            print(f"Current:  {current_hash[:10]}...")
            # Optional: You could trigger a firewall block here!
            break 
        else:
            print(".", end="", flush=True) # Heartbeat

if __name__ == "__main__":
    monitor()import hashlib
import time
import os

# Configuration: Path to the file you want to protect
FILE_TO_WATCH = "secret_data.txt"

def calculate_hash(filepath):
    """Generates a SHA-256 hash for a file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            # Read in chunks to handle large files
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def monitor():
    print(f"[*] Initializing Sentinel on: {FILE_TO_WATCH}")
    # Create the baseline
    baseline_hash = calculate_hash(FILE_TO_WATCH)
    
    if baseline_hash is None:
        print("[!] Error: File not found. Create the file first!")
        return

    print("[+] Baseline established. Monitoring...")

    while True:
        time.sleep(5) # Wait 5 seconds
        current_hash = calculate_hash(FILE_TO_WATCH)

        if current_hash != baseline_hash:
            print(f"\n[!!!] ALERT: {FILE_TO_WATCH} HAS BEEN TAMPERED WITH!")
            print(f"Original: {baseline_hash[:10]}...")
            print(f"Current:  {current_hash[:10]}...")
            # Optional: You could trigger a firewall block here!
            break 
        else:
            print(".", end="", flush=True) # Heartbeat

if __name__ == "__main__":
    monitor()

