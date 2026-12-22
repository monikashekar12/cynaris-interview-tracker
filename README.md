### Cynaris Interview Tracker

A Frappe application for tracking candidate interview stages, managing recruitment progress, and monitoring applicant status through a centralized dashboard and REST API.

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch feat/cynaris-w2d1-monika
bench install-app cynaris_interview_tracker
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/cynaris_interview_tracker
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade
### CI

This app can use GitHub Actions for CI. The following workflows are configured:

- CI: Installs this app and runs unit tests on every push to `develop` branch.
- Linters: Runs [Frappe Semgrep Rules](https://github.com/frappe/semgrep-rules) and [pip-audit](https://pypi.org/project/pip-audit/) on every pull request.


### License

mit
### Interview Pipeline Tracking

This feature provides a centralized recruitment pipeline for tracking Job Applicants through six stages:

- Screening
- Technical Round 1
- Technical Round 2
- HR Round
- Offered
- Rejected

#### Features

- Custom Pipeline Stage field in the Job Applicant DocType.
- Colored pipeline status indicators in the Job Applicant list view.
- API to update an applicant's pipeline stage with validation.
- Dashboard API to count applicants by pipeline stage for the current date.

#### API Endpoints

**1. Update Pipeline Stage**

`POST /api/method/cynaris_interview_tracker.api.interview_pipeline.update_pipeline_stage`

Parameters:
- `applicant_id`: Job Applicant document ID.
- `stage`: New pipeline stage.

**2. Get Pipeline Dashboard**

`GET /api/method/cynaris_interview_tracker.api.interview_pipeline.get_pipeline_dashboard`

Returns the current date, total applicants created today, and applicant counts grouped by pipeline stage.

Both endpoints require an authenticated Frappe session.

#### Validation

The update API checks:
- Applicant ID is provided.
- Pipeline stage is valid.
- Applicant exists.
- Current user has permission to update the applicant.
# cynaris-interview-tracker
A Frappe-based Interview Tracking System for managing candidate recruitment stages, updating applicant pipeline status, and monitoring recruitment progress through REST APIs and a dashboard.

## Debugging and Error Logging

The AI resume API uses Groq as its primary provider and OpenRouter as a fallback. Provider failures are recorded in Frappe Error Logs using frappe.log_error() for easier debugging.

### Testing

Test cases are located in cynaris_interview_tracker/tests/test_ai_resume.py. They cover missing applicant IDs and missing applicant profile information.
