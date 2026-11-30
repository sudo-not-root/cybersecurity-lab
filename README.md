# Cybersecurity Lab

A hands-on cybersecurity lab designed to develop practical skills in network security, intrusion detection, digital forensics, Linux administration, container management, and security automation.

## Lab Objectives

- Develop practical cybersecurity and digital forensic skills.
- Build and maintain a controlled security testing environment.
- Analyze network traffic and security events.
- Create and test custom intrusion detection signatures.
- Examine forensic images and verify digital evidence integrity.
- Develop Python scripts for cybersecurity and forensic analysis.
- Document technical configurations and practical exercises.

## Lab Infrastructure

| Component | Configuration |
|---|---|
| Hypervisor | VMware Workstation |
| Operating System | Ubuntu 26.04.1 LTS |
| Processor | 4 virtual CPUs |
| Memory | 6 GB |
| Storage | 60 GB virtual disk |
| Networking | VMware NAT |
| Firewall | UFW |
| Remote Administration | OpenSSH |
| Container Engine | Docker |
| Container Management | Portainer CE |
| Web Server | Nginx |
| Version Control | Git and GitHub |

## Cybersecurity Tools

### Network Security and Intrusion Detection

| Tool | Purpose |
|---|---|
| Nmap | Network discovery and service identification |
| Wireshark | Network protocol and packet analysis |
| tcpdump | Command-line packet capture |
| Snort 3 | Signature-based network intrusion detection |
| LibDAQ | Network packet acquisition |

### Digital Forensics

| Tool | Purpose |
|---|---|
| Autopsy 4.23.1 | Forensic image examination and artifact analysis |
| Sleuth Kit 4.15.0 | File system and disk image analysis |
| SHA-256 | Digital evidence integrity verification |

### Scripting and Automation

| Tool | Purpose |
|---|---|
| Python | Security automation and forensic scripting |
| Bash | Linux administration and automation |
| jq | Structured JSON security event analysis |
| Git | Configuration and documentation version control |

## Container Environment

Docker provides the container infrastructure for the lab.

- Portainer CE provides graphical container management.
- Nginx provides a controlled HTTP service for network analysis.
- Published container services are restricted to localhost.
- Container traffic provides a controlled source of network activity for security testing.

## Intrusion Detection System

Snort 3.13.2.0 and LibDAQ 3.0.29.0 were compiled from their official source repositories.

The IDS configuration includes:

- 4,263 enabled detection rules at initial validation.
- Community and custom detection signatures.
- Live network traffic monitoring.
- Offline PCAP analysis.
- Persistent human-readable and JSON alert logging.
- Systemd service management.
- Automatic startup at system boot.

Snort operates in passive IDS mode on the primary network interface.

### Custom Detection Signatures

| Signature ID | Detection |
|---|---|
| 1000001 | ICMP Echo Request |
| 1000002 | TCP Connection Attempt to Port 8080 |
| 1000003 | HTTP GET Request to Port 8080 |

All three custom signatures were successfully validated using controlled laboratory traffic.

Additional documentation: [Snort 3 Configuration](documentation/snort3.md)

## Digital Forensics Environment

Autopsy and Sleuth Kit provide capabilities for examining forensic disk images and analyzing file system artifacts.

Practical exercises include:

- Forensic image examination.
- FAT32 file system analysis.
- File metadata examination.
- File identification and encoding analysis.
- SHA-256 evidence integrity verification.
- Comparison of original evidence and working copies.

## Python Scripts

### Evidence Hashing

`scripts/hash_evidence.py`

Calculates the SHA-256 hash of a specified file and reports its filename, size, and hash value.

Usage:

```bash
python3 scripts/hash_evidence.py /path/to/file
```

The script was validated against the Linux `sha256sum` utility.

## Practical Exercises

- Linux system administration.
- Container deployment and management.
- Network scanning and service identification.
- Live network packet capture.
- Offline packet capture analysis.
- Custom IDS signature development.
- Intrusion detection alert analysis.
- JSON security event filtering.
- Forensic disk image examination.
- Digital evidence integrity verification.
- Python-based cybersecurity scripting.

## Repository Structure

```text
cyberlab/
├── configurations/
│   └── snort3/
│       ├── local.rules
│       └── snort3.service
├── documentation/
│   └── snort3.md
├── scripts/
│   └── hash_evidence.py
├── .gitignore
└── README.md
```

## Security and Evidence Handling

All security testing is conducted within an authorized laboratory environment.

Forensic evidence, case databases, packet captures, security logs, credentials, and examination reports are excluded from version control.

The intrusion detection system operates passively. Detection alerts require further analysis and do not independently establish malicious activity.

## Future Development

- Python-based IDS alert analysis.
- AI-assisted intrusion detection.
- Security event correlation.
- Automated detection rule updates.
- Additional forensic analysis scripts.
- Docker network monitoring.
- Security information and event management integration.

## Author

Wade L. Dickinson Jr.

- Cybersecurity and Digital Forensics Student
- George Mason University
- United States Marine Corps Veteran

### Professional Profiles

- [GitHub](https://github.com/sudo-not-root)
- [LinkedIn](https://www.linkedin.com/in/wade-dickinson-a6a096a0/)
