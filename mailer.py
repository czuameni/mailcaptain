import pandas as pd
import smtplib
from email.mime.text import MIMEText
import json
import os
import time
from datetime import datetime


LOG_FILE = "log.txt"
ERROR_FILE = "errors.txt"


def log(message: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] {message}"

    print(full_message)

    with open(LOG_FILE, "a") as f:
        f.write(full_message + "\n")


def log_error(message: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] {message}"

    print(full_message)

    with open(ERROR_FILE, "a") as f:
        f.write(full_message + "\n")


def load_config():
    try:
        with open("config.json", "r") as f:
            config = json.load(f)
        log("[INFO] Config loaded")
        return config
    except Exception as e:
        log_error(f"[CRITICAL] Failed to load config: {e}")
        return None


def send_email(smtp_server, smtp_port, sender_email, password, receiver_email, subject, message):
    try:
        msg = MIMEText(message)
        msg["Subject"] = subject
        msg["From"] = sender_email
        msg["To"] = receiver_email

        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, msg.as_string())

        return "SENT"

    except Exception as e:
        return f"FAILED: {e}"


def main():
    config = load_config()

    if config is None:
        return

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, "Processor X", "processor", "output", "merged_cleaned.csv")

    report_path = os.path.join("data", "report.csv")

    if not os.path.exists(data_path):
        log_error(f"[ERROR] Input file not found: {data_path}")
        return

    try:
        df = pd.read_csv(data_path)
        log("[INFO] Loaded data from Processor X")
    except Exception as e:
        log_error(f"[ERROR] Failed to load CSV: {e}")
        return

    required_columns = ["name", "email"]

    for col in required_columns:
        if col not in df.columns:
            log_error(f"[ERROR] Missing column: {col}")
            return

    delay = config.get("delay_seconds", 0)

    results = []

    for _, row in df.iterrows():
        name = row["name"]
        email = row["email"]

        message = config["message"].format(name=name)

        status = send_email(
            config["smtp_server"],
            config["smtp_port"],
            config["email"],
            config["password"],
            email,
            config["subject"],
            message
        )

        log(f"[{status}] {email}")

        if "FAILED" in status:
            log_error(f"[ERROR] {email} → {status}")

        results.append({
            "name": name,
            "email": email,
            "status": status
        })

        if delay > 0:
            log(f"[INFO] Waiting {delay} seconds...")
            time.sleep(delay)

    report_df = pd.DataFrame(results)

    try:
        report_df.to_csv(report_path, index=False)
        log(f"[DONE] Report saved to {report_path}")
    except Exception as e:
        log_error(f"[ERROR] Failed to save report: {e}")


if __name__ == "__main__":
    main()