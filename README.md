# PlaywrightAgents

This repository demonstrates a Playwright agent workflow with Planner, Generator, and Healer agents, plus a Python Playwright automation example for the VWO login workflow.

## Part 1: Setting Up Playwright Agents in VS Code

- Install Node.js (latest LTS) and Git.
- Open this repository in VS Code.
- Install the Playwright extension if needed.
- Ensure the repo contains `.github/agents/playwright-test-planner.agent.md`, `.github/agents/playwright-test-generator.agent.md`, and `.github/agents/playwright-test-healer.agent.md`.
- Start the MCP server with:

```powershell
npm install
npx playwright run-test-mcp-server
```

## Part 2: Creating Your First AI-Generated Playwright Test

- Use the Planner agent to explore the application and generate a test plan.
- The Planner saves a Markdown plan under `specs/`.
- Use the Generator agent to execute the plan and generate Playwright test code.
- Generated tests can be placed alongside `seed.spec.ts` or in a dedicated test folder.

## Part 3: How the Playwright Test Planner Works

- The Planner explores the application using a browser snapshot.
- It identifies interactive elements, user flows, and validation points.
- It writes scenarios with clear step-by-step instructions and expected results.
- In this repo, the Planner agent is defined in `.github/agents/playwright-test-planner.agent.md`.

## Part 4: AI Test Generation with Playwright Generator

- The Generator reads the Planner's test plan and executes each step in the browser.
- It converts recorded actions into a Playwright test script.
- Generated tests should include comments and follow the scenario names.
- In this repo, the Generator agent is defined in `.github/agents/playwright-test-generator.agent.md`.

## Part 5: Self-Healing Playwright Tests with the Healer Agent

- The Healer runs failing tests and diagnoses issues such as broken selectors or timing problems.
- It captures snapshots, inspects console logs, and updates the test code.
- If a failure cannot be resolved reliably, it can mark the test as `test.fixme()`.
- In this repo, the Healer agent is defined in `.github/agents/playwright-test-healer.agent.md`.

## Part 6: Integrating Playwright Agents with GitHub Copilot Agent Mode

- Use GitHub Copilot Agent Mode to orchestrate Planner, Generator, and Healer agents from within VS Code.
- Open the Agent Chat panel and select the desired agent.
- The agents can collaborate by passing plan artifacts and test files.
- This repository already includes the necessary agent definitions for that workflow.

## Part 7: CI/CD Automation Using Playwright Agents

- Automate the full workflow in CI/CD by running:

```powershell
npm test
```

- Optionally attach the MCP server and the agent workflow to pipeline steps.
- Use generated artifacts such as test reports, screenshots, and logs for quality gates.

## Repository Contents

- `.github/agents/` — agent definitions for Planner, Generator, and Healer.
- `seed.spec.ts` — example Playwright test seed file.
- `README_PYTHON.md` — Python Playwright workflow documentation.
- `requirements.txt` — Python dependency list.
- `vwo_login_automation.py` — Python Playwright automation script for VWO login.
- `vwo-login-results.md` — recorded login test results.

## Running the Python Workflow

```powershell
py -m pip install -r requirements.txt
py -m playwright install chromium
py vwo_login_automation.py
```

## Running the Node Playwright Workflow

```powershell
npm install
npx playwright install
npm test
```
