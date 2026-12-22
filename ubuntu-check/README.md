# Ubuntu weak settings check

A Python script that checks an Ubuntu server for five common weak settings,
the kind of quick audit done before hardening a system.

## What it checks
1. **Firewall:** is ufw turned on?
2. **SSH:** can people log in with a password, or as root?
3. **Updates:** are security updates waiting?
4. **Admin accounts:** does any account besides root have UID 0?
5. **SUID programs:** which programs run with their owner's power?

## How to run it
    sudo python3 check.py

## Results on my lab server (Ubuntu 26.04)
| Check | Result |
|---|---|
| Firewall | WEAK: inactive |
| SSH password login | WEAK: allowed |
| SSH root login | OK: key only |
| Updates | OK: none waiting |
| UID 0 accounts | OK: root only |
| SUID programs | Normal Ubuntu list |

Next: fix the two weak settings and rerun to show the before and after.

*Tested only on a virtual machine I own.*
