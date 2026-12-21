# Task 1 — Basic Network Sniffer

A beginner-friendly Python network sniffer built with `scapy`. It captures
live packets on your own machine and prints the Source IP, Destination IP,
Protocol, Source/Destination Port, and Packet Length for each one.

## 1. Requirements

- Windows 10/11
- Python 3.9+ installed (check with `python --version` in a terminal)
- **Npcap** (Windows packet-capture driver that scapy needs)
  - Download: https://npcap.com/#download
  - During install, tick **"Install Npcap in WinPcap API-compatible Mode"**

## 2. Installation (run once)

Open **VS Code**, open a terminal (`` Ctrl + ` ``), navigate to this folder, then run:

```bash
pip install scapy
```

## 3. How to Run

Network sniffing needs low-level access to your network card, so you must
run the terminal **as Administrator**:

1. Click Start → type `cmd` or `PowerShell` → right-click → **"Run as administrator"**
2. `cd` into this folder, e.g.:
   ```bash
   cd C:\Users\<you>\Cyber_Security_Month1\Task1_Network_Sniffer
   ```
3. Run the script:
   ```bash
   python network_sniffer.py
   ```
4. To generate some traffic to capture, open a browser and visit a couple
   of websites while the script is running.
5. Press `CTRL + C` to stop the capture.

## 4. Expected Output (sample)

```
======================================================================
 BASIC NETWORK SNIFFER - Arch Technologies Internship (Task 1)
======================================================================
Capturing packets on your local network interface...
Press CTRL + C to stop capturing.

[0001] 14:32:10 | TCP   | 192.168.1.5:51322  ->  142.250.66.14:443 | Length: 66 bytes
[0002] 14:32:10 | TCP   | 142.250.66.14:443  ->  192.168.1.5:51322 | Length: 66 bytes
[0003] 14:32:11 | UDP   | 192.168.1.5:59211  ->  8.8.8.8:53        | Length: 74 bytes

Capture stopped by user. Total packets captured: 3
```

Your actual IP addresses and ports will differ — this is just a sample
so you know what "working" looks like.

## 5. Screenshots to Take (for the report)

- **Screenshot 1:** VS Code with `network_sniffer.py` open, showing the code.
- **Screenshot 2:** Administrator terminal running `pip install scapy` completing successfully.
- **Screenshot 3:** Terminal showing the sniffer running and printing live captured packets.
- **Screenshot 4:** Terminal after pressing `CTRL + C`, showing the "Capture stopped" summary line.

## 6. Troubleshooting

| Problem | Fix |
|---|---|
| `PermissionError` or no packets appear | Run the terminal **as Administrator**; make sure **Npcap** is installed. |
| `ModuleNotFoundError: No module named 'scapy'` | Run `pip install scapy` again, in the same terminal/environment you're using to run the script. |
| Script runs but captures 0 packets | Make sure you generate traffic (browse a website) while it's running, and that you're not on a VPN that hides the interface. |
| Npcap install fails / conflicts with Wireshark's driver | Choose "WinPcap API-compatible Mode" during Npcap setup; if Wireshark is installed, its Npcap version is usually already fine. |

## 7. Scope Note

This sniffer only observes traffic visible to your own network adapter
(your own device's traffic). It is intended strictly for learning packet
structure on a network/device you own or are authorized to monitor.
