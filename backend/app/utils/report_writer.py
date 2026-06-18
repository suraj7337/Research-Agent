from pathlib import Path
import datetime

REPORT_DIR = Path("app/reports")

def write_report(report :str):
    timestamp = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )
    file_name = "report_" + timestamp +".md"
    file_path = REPORT_DIR / file_name

    with open(file_path,"w", encoding="utf-8") as f:
        f.write(report)

    return file_path
