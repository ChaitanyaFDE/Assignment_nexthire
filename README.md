# QA Lead Assignment

This project contains the API script and tests, an importable Postman collection, and a Playwright smoke test for the Rahul Shetty Academy practice page.

## Setup

Use Python 3.10 or later:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Task 1: Fetch and save posts

```powershell
python fetch_posts.py
```

The script checks for HTTP 200, validates the required keys on every post, and writes the first five posts to [data/first_5_posts.json](data/first_5_posts.json).

## Tasks 2 and 4: Run tests

```powershell
pytest -v
```

The API suite checks status, response time under two seconds, and JSON Schema for `/posts`, `/comments`, and `/users`. The browser smoke test checks the practice page title and interacts with a radio button and dropdown. The API tests require network access; the browser test additionally requires the Chromium browser installed by Playwright.

## Task 3: Postman

Import [postman/JSONPlaceholder.postman_collection.json](postman/JSONPlaceholder.postman_collection.json) into Postman. The collection includes GET `/posts`, POST `/posts`, and DELETE `/posts/{postId}` requests and response assertions. The POST request uses collection variables for its title and body.

## Task 5: Strategy and leadership

### Sprint velocity is dropping due to flaky automation

I would make stability a sprint priority rather than asking the team to absorb unreliable failures. First, I would baseline flaky-test rate, reruns, failure causes, and time lost, then triage the highest-impact tests with the four engineers. We would classify failures (product defect, test defect, data/environment, timing, or dependency), capture evidence, and fix root causes such as shared mutable data, brittle selectors, uncontrolled waits, and environment coupling. Quarantine only tests that block trustworthy feedback, with an owner, defect ticket, and removal date; never silently treat a rerun as a pass. Add deterministic test data, explicit synchronization, isolated environments, and useful failure artifacts. Review the flake dashboard and quarantine aging each sprint, and protect capacity for reliability work while communicating the velocity impact and recovery trend to stakeholders.

### Two critical client bugs escaped during a production release

I would first coordinate incident response: acknowledge and assess customer impact, help engineering mitigate or roll back safely, communicate status and workarounds, and verify the fix with focused regression tests before release. Then I would run a blameless, evidence-based escape review for each bug: expected behavior, detection opportunities, requirement/risk gaps, test coverage and data, environment differences, code review, and release gates. Convert findings into traceable corrective actions—tests at the appropriate unit/API/UI level, improved acceptance criteria and risk-based scenarios, environment parity or observability changes, and targeted review or release checks—with a named owner and due date. Verify the actions in CI and track recurrence/escape metrics; do not respond by adding indiscriminate tests or relying on a sign-off checklist alone.
