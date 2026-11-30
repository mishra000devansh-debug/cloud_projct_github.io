# Cloud SDK Installation & Configuration Assistant — Prototype

A Flask-based academic prototype based on the uploaded VGU project presentation/report.

## Features
- Smart OS Audit: read-only inspection of the Python server's OS, architecture, Python version, PATH and `gcloud` availability.
- SDK Provisioning: platform-specific Windows/Linux/macOS installation guidance.
- OAuth & Authentication: safe display of `gcloud auth login`; credentials are never collected by the website.
- Project Switcher: generates project and compute-zone configuration commands.
- Plugin Manager: generates guidance for `kubectl`, `gsutil`, `bq`, and `gke-gcloud-auth-plugin`.
- Diagnostics: checks Python and `gcloud` availability and displays follow-up CLI commands.

## Run on Windows
1. Install Python 3.8 or later.
2. Extract this ZIP.
3. Open Command Prompt or PowerShell in the extracted folder.
4. Run:
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## Run on Linux/macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000.

## Important prototype limitations
This is a demonstration UI, not a production installer. The website does not download or install the SDK, alter PATH, configure SSL certificates, initiate OAuth, store credentials, or run cloud commands. The audit and diagnostic endpoints inspect the machine running the Flask server, not a remote browser visitor's computer. Commands are generated for the user to review and run in their own terminal.

For a production version, add official release metadata and checksum/signature validation, OS-specific installer adapters, explicit consent and rollback for system changes, secure OAuth integration, structured logs, and cross-platform tests.
