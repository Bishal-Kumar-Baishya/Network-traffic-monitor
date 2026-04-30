# Network traffic monitor
A lightweight Python tool that monitors your system's active network connections in real time.

## How to run
Install psutil module by running in terminal:- `pip install psutil` , and 'pip install colorama', then:-

- python network_monitor.py --interval `your value`

## About the tool
This tool monitors active network connections on the machine in real time and logs them to a file. It helps detect suspicious outbound connections, unexpected listeners, or unknown processes making network activity.
It logs in network_log.txt file. (The file is not included in repo for security reasons)
- Added process name lookup, loopback filter, and configurable interval. The new interval flag lets user decide the time of cycle.
- Added suspicious connection detection with alerts and colorama highlighting.


## Built with
- Python 3
- psutil module
- datetime module
- time module
- colorama module

## Purpose
This tool demonstrates the monitoring of a machine's network activity to detect suspicious or unexpected connections.