import subprocess
import sys
import os

OUTPUT_FILE = "scan_output.txt"
IMPORTANT_FILE = "important_results.txt"


def run_dirb(target):
    print(f"[+] Running DIRB scan on {target}")

    command = ["dirb", target]

    with open(OUTPUT_FILE, "w") as f:
        subprocess.run(command, stdout=f)


def filter_results():
    print("[+] Filtering important status codes")

    with open(OUTPUT_FILE, "r") as f:
        lines = f.readlines()

    important = []

    for line in lines:
        if "CODE:200" in line or "CODE:403" in line:
            important.append(line)

    with open(IMPORTANT_FILE, "w") as f:
        f.writelines(important)


def main():
    if len(sys.argv) != 2:
        print("Usage: python scanner.py http://target")
        return

    target = sys.argv[1]

    run_dirb(target)
    filter_results()

    print("[✓] Scan completed")
    print(f"[✓] Important results saved in {IMPORTANT_FILE}")


if __name__ == "__main__":
    main()
