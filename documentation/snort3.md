# Snort 3 Intrusion Detection System

## Overview

Snort 3 was installed and configured in the Ubuntu CyberLab environment to support network intrusion detection, packet inspection, signature-based detection, and security event analysis.

## Installed Components

| Component | Version |
|---|---|
| Snort | 3.13.2.0 |
| LibDAQ | 3.0.29.0 |
| Hyperscan | 5.4.2 |
| Operating mode | Passive IDS |
| Capture module | PCAP |
| Enabled rules | 4,263 |

Snort and LibDAQ were compiled from their official GitHub source repositories.

## Configuration

- Executable: `/usr/local/bin/snort`
- Configuration: `/usr/local/etc/snort/snort.lua`
- Community rules: `/usr/local/etc/snort/rules/snort3-community.rules`
- Custom rules: `/usr/local/etc/snort/rules/local.rules`
- Log directory: `/var/log/snort/`
- Systemd service: `snort3.service`

## Network Monitoring

| Interface | Purpose | Status |
|---|---|---|
| ens33 | Primary VM network interface | Verified |
| lo | Localhost traffic | Verified |
| Docker bridges | Container network traffic | Not tested |

The systemd service monitors ens33 and starts automatically when Ubuntu boots.

## Custom Detection Rules

| SID | Description |
|---|---|
| 1000001 | ICMP Echo Request Detected |
| 1000002 | HTTP Connection Attempt |
| 1000003 | HTTP GET Request Detected |

All three custom signatures were successfully tested using authorized laboratory traffic.

## Logging

Two persistent alert formats are configured:

- `alert_fast.txt` — Human-readable security alerts.
- `alert_json.txt` — Structured security events for automated analysis.

Both loggers have a configured file size limit of 50 MB.

The event queue was configured with a maximum queue size of 16 and a logging limit of 16 events per packet.

## Validation Results

| Test | Result |
|---|---|
| Configuration validation | Passed — zero warnings |
| Community rule loading | Passed |
| Custom rule detection | Passed |
| Live loopback monitoring | Passed |
| Primary network interface monitoring | Passed |
| Offline PCAP analysis | Passed |
| Persistent text logging | Passed |
| Persistent JSON logging | Passed |
| Systemd background detection | Passed |
| Automatic startup configuration | Enabled |

## Security Considerations

Snort operates as a passive intrusion detection system and does not block network traffic.

The custom rules detect laboratory activity and do not independently establish malicious intent.

Network captures, forensic evidence, case databases, and security logs are excluded from the Git repository.

## Future Development

- Python-based JSON alert analysis
- Automated security event classification
- Detection rule tuning
- Automated community rule updates
- Docker network monitoring
- AI-assisted intrusion detection and analysis

## References

- https://github.com/snort3/snort3
- https://github.com/snort3/libdaq
- https://www.snort.org/
- https://docs.snort.org/
