"""
report_generator.py — Automated test execution report generator.
Generates HTML summary reports from pytest results.
"""

import json
import os
from datetime import datetime
from utils.logger import get_logger

logger = get_logger(__name__)

REPORT_DIR = "reports"
os.makedirs(REPORT_DIR, exist_ok=True)


class ReportGenerator:
    """Generates a structured HTML report from test execution data."""

    def __init__(self):
        self.results = []
        self.start_time = datetime.now()

    def add_result(self, test_name: str, status: str, duration: float, message: str = ""):
        """
        Add a test result entry.

        Args:
            test_name: Name of the test case.
            status: 'PASS', 'FAIL', or 'SKIP'.
            duration: Test duration in seconds.
            message: Optional failure message or note.
        """
        self.results.append({
            "test_name": test_name,
            "status": status,
            "duration": round(duration, 3),
            "message": message,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        logger.info(f"Recorded result: [{status}] {test_name}")

    def generate_html_report(self, filename: str = "execution_report.html"):
        """Generate a styled HTML report from recorded results."""
        report_path = os.path.join(REPORT_DIR, filename)
        passed = sum(1 for r in self.results if r["status"] == "PASS")
        failed = sum(1 for r in self.results if r["status"] == "FAIL")
        skipped = sum(1 for r in self.results if r["status"] == "SKIP")
        total = len(self.results)
        duration = (datetime.now() - self.start_time).seconds

        rows = ""
        for r in self.results:
            color = {"PASS": "#22c55e", "FAIL": "#ef4444", "SKIP": "#f59e0b"}.get(r["status"], "#gray")
            rows += f"""
            <tr>
                <td>{r['test_name']}</td>
                <td style="color:{color}; font-weight:bold;">{r['status']}</td>
                <td>{r['duration']}s</td>
                <td>{r['message']}</td>
                <td>{r['timestamp']}</td>
            </tr>"""

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Test Execution Report</title>
    <style>
        body {{ font-family: 'Segoe UI', sans-serif; background: #0f172a; color: #e2e8f0; margin: 0; padding: 20px; }}
        h1 {{ color: #38bdf8; }} h2 {{ color: #94a3b8; }}
        .summary {{ display: flex; gap: 20px; margin: 20px 0; }}
        .card {{ background: #1e293b; padding: 20px 30px; border-radius: 12px; text-align: center; }}
        .card .num {{ font-size: 2rem; font-weight: bold; }}
        .pass {{ color: #22c55e; }} .fail {{ color: #ef4444; }} .skip {{ color: #f59e0b; }}
        table {{ width: 100%; border-collapse: collapse; background: #1e293b; border-radius: 10px; overflow: hidden; }}
        th {{ background: #334155; padding: 12px; text-align: left; }}
        td {{ padding: 10px 12px; border-bottom: 1px solid #334155; }}
        tr:hover {{ background: #273449; }}
    </style>
</head>
<body>
    <h1>🤖 Automation Test Execution Report</h1>
    <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Duration: {duration}s</p>
    <div class="summary">
        <div class="card"><div class="num">{total}</div><div>Total</div></div>
        <div class="card"><div class="num pass">{passed}</div><div>Passed</div></div>
        <div class="card"><div class="num fail">{failed}</div><div>Failed</div></div>
        <div class="card"><div class="num skip">{skipped}</div><div>Skipped</div></div>
    </div>
    <h2>Test Results</h2>
    <table>
        <tr><th>Test Name</th><th>Status</th><th>Duration</th><th>Message</th><th>Timestamp</th></tr>
        {rows}
    </table>
</body>
</html>"""

        with open(report_path, "w") as f:
            f.write(html)

        logger.info(f"HTML report saved: {report_path}")
        return report_path

    def save_json_report(self, filename: str = "execution_report.json"):
        """Save results as JSON for CI/CD pipeline consumption."""
        report_path = os.path.join(REPORT_DIR, filename)
        with open(report_path, "w") as f:
            json.dump(self.results, f, indent=2)
        logger.info(f"JSON report saved: {report_path}")
        return report_path
