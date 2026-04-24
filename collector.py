import subprocess
import os
from datetime import datetime

def collect():
    # Setup directory and filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"forensic_snapshot_{timestamp}.txt"
    
    print(f"[*] Starting artifact collection...")
    print(f"[*] Output will be saved to: {output_file}")

    commands = {
        "SYSTEM_INFO": "systeminfo",
        "RUNNING_PROCESSES": "tasklist /v",
        "NETWORK_CONNECTIONS": "netstat -ano",
        "DNS_CACHE": "ipconfig /displaydns",
        "ENVIRONMENT_VARIABLES": "set"
    }

    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"FORENSIC SNAPSHOT REPORT\n")
            f.write(f"Timestamp: {timestamp}\n")
            f.write("="*50 + "\n\n")

            for label, cmd in commands.items():
                f.write(f"--- {label} ---\n")
                try:
                    # Run the system command and capture output
                    output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT).decode()
                    f.write(output)
                except Exception as e:
                    f.write(f"Error collecting {label}: {str(e)}")
                f.write("\n" + "="*50 + "\n\n")

        print(f"[+] Collection complete. Files saved.")
        
    except Exception as e:
        print(f"[-] Critical Error: {e}")

if __name__ == "__main__":
    collect()