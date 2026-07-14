PlaywrightAgents — Agent Documentation

Overview

This repository includes Playwright-based agents to help plan, generate, and heal Playwright tests using the Playwright MCP agent model. The agents in this project are:

- playwright-test-planner — creates comprehensive test plans from exploratory inspection of the app
- playwright-test-generator — runs planned scenarios in a headful / headless browser and emits Playwright test source files
- playwright-test-healer — debugs and repairs failing Playwright tests

Existing agent definitions and support files

The repository already contains the agent definition markdown files used by the Playwright MCP tooling:

- .github\agents\playwright-test-planner.agent.md
- .github\agents\playwright-test-generator.agent.md
- .github\agents\playwright-test-healer.agent.md

There is also a small specs directory for human-readable test plans:

- specs\README.md

How the agents work (summary)

1) MCP server

The local MCP server used by these agents is exposed by the Playwright CLI. The agent definitions expect a server command similar to:

  npx playwright run-test-mcp-server

This is already referenced inside the agent .md files under the mcp-servers section.

2) Planner (playwright-test-planner)

Purpose: explore the application and produce a human-readable test plan (markdown) that lists scenarios, steps, and expected outcomes.
Usage notes:
- The planner uses browser inspection tools to discover interactive elements and map user flows.
- It should save the final test plan via the planner_save_plan tool (as a markdown file in specs/ or other chosen location).

3) Generator (playwright-test-generator)

Purpose: execute each test plan scenario in a real browser session (via generator_setup_page and browser_* tools) and write a Playwright test source file from the logged actions.
Usage notes:
- The generator will produce one test per file, placed under the test suite (file name: fs-safe scenario name).
- The generated test includes comments containing original step text and follows the documented format in the generator agent definition.

4) Healer (playwright-test-healer)

Purpose: when tests fail, the healer runs failing tests, captures snapshots and console logs, diagnoses brittle selectors/timing issues, and edits the test code to repair failures.
Usage notes:
- The healer runs test_run and test_debug, inspects snapshots and logs, updates selectors and assertions, and re-runs tests until they pass or are marked fixme.

Where to find the authoritative Playwright docs

Playwright Test Agents docs (recommended reading): https://playwright.dev/docs/test-agents

Next steps and recommendations

- The repository already contains the essential agent .md definitions under .github\agents. If you want separate user-facing docs or per-agent guides, tell me whether you prefer them in the repository root (e.g., PLANNER.md, GENERATOR.md, HEALER.md) or inside a docs\ folder. I can create those files and include examples and usage commands.

- If you want, I can also:
  - Generate a sample specs/plan.md using the Planner format
  - Run the MCP server and demonstrate a generate/heal cycle (requires permission to run commands)

If you'd like the separate per-agent markdown files added (planner, generator, healer) say which location you prefer: root or docs\\. If you want me to run and verify the agents by starting the MCP server and executing a sample plan, confirm and I will proceed to run the Playwright MCP server and show the steps I run.
