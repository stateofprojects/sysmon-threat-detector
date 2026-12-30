# Sysmon Threat Detector

A Python tool that reads Sysmon logs and flags suspicious commands, like PowerShell running in a hidden window. It checks for words like hidden, bypass and enc.

# How to run it
1. Install Sysmon from https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon
2. Install it with `sysmon64 -i` in an admin terminal
3. Run `detector.py` as admin

# What's next
- 'enc' sometimes matches normal words, fix incoming