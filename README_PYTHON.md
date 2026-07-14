# Python Playwright Workflow for PlaywrightAgents

This repository now includes a Python-based Playwright automation workflow for the VWO login page.

## Setup
1. Install Python dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

2. Install the Playwright browser binaries:

   ```powershell
   py -m playwright install chromium
   ```

## Run the automation

```powershell
py vwo_login_automation.py
```

## Implemented cases

- Verify login page loads with email, password, and sign-in controls
- Verify "Sign in with Google", "Sign in using SSO", and "Sign in with Passkey" options
- Verify password visibility toggle behavior
- Run a login attempt with invalid credentials and confirm the error message
