#!/usr/bin/env python3
"""check.py: checks an Ubuntu server for 5 common weak settings."""
import subprocess

def run(cmd):
    """Run a shell command and return what it prints."""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()

print("=== Ubuntu weak settings check ===")

# 1. Is the firewall on?
fw = run("ufw status")
print("\n1. Firewall:", fw.splitlines()[0] if fw else "unknown")
print("   WEAK" if "inactive" in fw else "   OK")

# 2. Can people log in over SSH with a password, or as root?
ssh = run("sshd -T | grep -i -e passwordauthentication -e permitrootlogin")
print("\n2. SSH settings:\n   " + ssh.replace("\n", "\n   "))
weak = "passwordauthentication yes" in ssh or "permitrootlogin yes" in ssh
print("   WEAK" if weak else "   OK")

# 3. Are updates waiting?
upd = [l for l in run("apt list --upgradable 2>/dev/null").splitlines() if "/" in l]
print(f"\n3. Updates waiting: {len(upd)}")
print("   WEAK" if upd else "   OK")

# 4. Does anyone besides root have full admin power?
admins = run("awk -F: '$3==0 {print $1}' /etc/passwd").split()
print("\n4. Accounts with admin power (UID 0):", ", ".join(admins))
print("   OK" if admins == ["root"] else "   WEAK")

# 5. Which programs run with their owner's power (SUID)?
suid = run("find / -perm -4000 -type f 2>/dev/null").splitlines()
print(f"\n5. SUID programs: {len(suid)} found")
for f in suid:
    print("  ", f)
print("   REVIEW: compare against the normal Ubuntu list")
