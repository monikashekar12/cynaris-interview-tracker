
# Cynaris Interview Tracker

A Frappe-based Interview Tracking System designed to simplify recruitment management. It helps recruiters track candidate interview stages, analyze resumes using AI, and monitor recruitment progress through APIs and a centralized dashboard.

## Features

### 1. Interview Pipeline Tracking

Manage applicants through six recruitment stages:

- Screening
- Technical Round 1
- Technical Round 2
- HR Round
- Offered
- Rejected

**Key capabilities:**
- Custom Pipeline Stage field in the Job Applicant DocType.
- Colored status indicators in the Job Applicant list view.
- API to update pipeline stages with validation.
- Dashboard API to monitor applicant counts by stage.

### 2. AI Resume Analysis

Integrates AI-powered resume analysis using:

- Groq as the primary AI provider.
- OpenRouter as the fallback provider.

**Key capabilities:**
- Generates AI-based resume summaries.
- Displays the generated summary in the Job Applicant form.
- Saves the generated summary to the applicant record.
- Logs provider failures in Frappe Error Logs for debugging.

## Technology Stack

- **Backend:** Python, Frappe Framework
- **Frontend:** JavaScript
- **Database:** MariaDB
- **AI Integration:** Groq, OpenRouter
- **Development Environment:** Docker

## Installation

### Prerequisites

- Frappe Framework v16
- ERPNext v16
- Python environment supported by Frappe
- Bench CLI

### Install the Application

Navigate to your Frappe bench directory:

```bash
cd $PATH_TO_YOUR_BENCH
```

Get the application:

```bash
bench get-app https://github.com/monikashekar12/cynaris-interview-tracker.git --branch feat/cynaris-w2d5-monika
```

Install it on your site:

```bash
bench --site your-site-name install-app cynaris_interview_tracker
```

Replace `your-site-name` with your actual Frappe site name.

## API Endpoints

### 1. Update Pipeline Stage

**Method:** POST

```text
/api/method/cynaris_interview_tracker.api.interview_pipeline.update_pipeline_stage
```

Parameters:
- `applicant_id`: Job Applicant document ID.
- `stage`: New pipeline stage.

### 2. Get Pipeline Dashboard

**Method:** GET

```text
/api/method/cynaris_interview_tracker.api.interview_pipeline.get_pipeline_dashboard
```

Returns:
- Current date.
- Total applicants created today.
- Applicant counts grouped by pipeline stage.

### 3. Generate AI Resume Summary

**Method:** POST

```text
/api/method/cynaris_interview_tracker.api.ai_resume.generate_resume_summary
```

Parameters:
- `applicant_id`: Job Applicant document ID.

Generates and saves an AI-powered resume summary using the configured AI provider.

All endpoints require an authenticated Frappe session.

## AI Provider Configuration

Configure your API keys securely in the Frappe site configuration:

```bash
bench --site your-site-name set-config groq_api_key "YOUR_GROQ_API_KEY"
bench --site your-site-name set-config openrouter_api_key "YOUR_OPENROUTER_API_KEY"
```

Never commit API keys, passwords, or other secrets to GitHub.

## Validation

The pipeline update API validates:

- Applicant ID is provided.
- Requested pipeline stage is valid.
- Applicant exists.
- Current user has permission to update the applicant.

## Testing

Run the application tests using:

```bash
bench --site your-site-name run-tests --app cynaris_interview_tracker
```

AI resume test cases are located in:

```text
cynaris_interview_tracker/tests/test_ai_resume.py
```

## Code Quality

This project uses pre-commit for code formatting and linting.

Install the hooks:

```bash
cd apps/cynaris_interview_tracker
pre-commit install
```

Configured tools include:

- Ruff
- ESLint
- Prettier
- Pyupgrade

## Continuous Integration

GitHub Actions workflows are configured for application checks and code quality validation.

- CI workflow for application installation and tests.
- Linting and security checks for pull requests.

## License

MIT
