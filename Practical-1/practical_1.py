import random

def load_and_explore_logs(file_path):
    print("--- PRACTICAL 1: Load and Explore Unstructured Log Data ---\n")
    
    # 1. Load raw log file lines
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
            log_lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: Could not find '{file_path}'. Make sure the script is in the same folder as cj.log!")
        return

    total_lines = len(log_lines)
    print(f"✅ Successfully loaded log file: '{file_path}'")
    print(f"Total Log Records Loaded: {total_lines:,}\n")
    
    # 2. Extract 5 random sample lines to manually inspect the pattern
    sample_size = min(5, total_lines)
    random_samples = random.sample(log_lines, sample_size)
    
    print(f"--- Displaying {sample_size} Random Sample Lines from cj.log ---")
    for idx, sample in enumerate(random_samples, 1):
        print(f"Sample {idx}:\n{sample.strip()}\n")
        
    print("="*60 + "\n")
    
    # 3. Log Structure Analysis
    print("--- Log Structure Analysis & Identified Useful Fields ---")
    print("""
    Identified Fields for Security & Analysis:
    1. IP Address      : Tracks the client host and helps detect attack sources (e.g. brute-force, scanners).
    2. Timestamp       : Used for time-series analysis and calculating request frequencies.
    3. HTTP Method     : 'GET', 'POST', etc. -> Identifies the incoming action type.
    4. Requested Resource: Endpoint/URL -> Crucial for inspecting SQL Injection or Path Traversal payloads.
    5. HTTP Status Code: '200' (OK), '404' (Not Found), '401' (Unauthorized), '500' (Server Error).
    6. Bytes Sent      : Monitors traffic volume and unexpected data exfiltration sizes.
    7. Referrer        : Shows where the traffic originated from.
    8. User-Agent      : Identifies browsers vs automated scanners (e.g. sqlmap, python-requests, curl).
    """)

if __name__ == "__main__":
    # Make sure cj.log is in the same folder as this script, or provide the path (e.g., "logs/cj.log")
    load_and_explore_logs("cj.log")