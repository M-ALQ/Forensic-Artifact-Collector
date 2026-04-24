# Forensic Artifact Collector
A Python-based utility designed for "Live Response" data collection during security incidents.

### Features
- **Volatile Data Capture**: Collects system information that would be lost upon a reboot.
- **Automated Evidence Gathering**: Executes multiple system-level commands and aggregates the output into a single timestamped report.
- **Forensic Scope**: Captures running processes, active network sockets (IPs and Ports), DNS cache entries, and environment variables.

### Artifacts Collected
1. **System Info**: OS version, uptime, and patch level.
2. **Process List**: All active executable tasks with verbose details.
3. **Network Sockets**: Established and listening connections (Netstat).
4. **DNS Cache**: Recent domain name resolutions.
5. **Environment Variables**: System-wide configuration settings.

### How It Works
The script utilizes the `subprocess` module to interface with the operating system's native diagnostic tools. It captures the standard output of these commands and writes them into a text file formatted for post-incident analysis.

### Usage
Run with Administrative/Root privileges for full data access:
`python collector.py`
