# MailCaptain — Email Automation System

MailCaptain is a Python-based email automation system designed to send personalized emails from structured CSV data.

It integrates with external data pipelines (e.g. Processor X) and supports automated email campaigns with logging, reporting, and error tracking.

---

## Features

* CSV-based email sending
* SMTP integration (Gmail / custom providers)
* Message personalization (`{name}`)
* Config-driven setup (JSON)
* Delay between emails (anti-spam)
* Execution logging (`log.txt`)
* Error tracking (`errors.txt`)
* Delivery report generation (`report.csv`)

---

## Project Structure

```
mailcaptain/
├── mailer.py
├── config.json
├── data/
│   └── report.csv
├── log.txt
└── errors.txt
```

---

## How It Works

Input:

```
name,email
John,john@mail.com
```

Output:

* Emails sent via SMTP
* Report generated:

```
name,email,status
John,john@mail.com,SENT
```

---

## Usage

Run:

```
python mailer.py
```

---

## Configuration

Example:

```json
{
  "smtp_server": "smtp.gmail.com",
  "smtp_port": 587,
  "email": "your_email@gmail.com",
  "password": "your_app_password",
  "subject": "Job Opportunity",
  "message": "Hello {name}, we have an opportunity for you.",
  "delay_seconds": 5
}
```

---

## Integration

Works with:

* Processor X (data pipeline)
* Any CSV-based data source

---

## Tech Stack

* Python
* pandas
* smtplib

---

## Purpose

Built as part of a system-oriented portfolio project demonstrating automation, integration, and real-world workflows.
