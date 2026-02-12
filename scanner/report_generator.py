from datetime import datetime

INPUT_FILE = "important_results.txt"
REPORT_FILE = "../reports/security_report.md"


def generate_report():
    with open(INPUT_FILE, "r") as f:
        findings = f.readlines()

    with open(REPORT_FILE, "w") as r:
        r.write("# Web Security Scan Report\n\n")
        r.write(f"Generated: {datetime.now()}\n\n")

        r.write("## Findings\n\n")

        if not findings:
            r.write("No important endpoints found.\n")
        else:
            for fnd in findings:
                r.write(f"- {fnd}")

    print("[✓] Report generated")


if __name__ == "__main__":
    generate_report()
