import requests
import frappe
from frappe import _


@frappe.whitelist()
def generate_resume_summary(applicant_id):
    """Generate an AI summary using Groq, with OpenRouter as fallback."""

    if not applicant_id:
        frappe.throw(_("Applicant ID is required."))

    applicant = frappe.get_doc("Job Applicant", applicant_id)
    applicant.check_permission("read")
    applicant.check_permission("write")

    # Build the prompt from available applicant profile information.
    # Note: The resume attachment itself is not extracted by this method.
    applicant_data = {
        "Applicant Name": applicant.applicant_name,
        "Job Title": applicant.job_title,
        "Designation": applicant.designation,
        "Country": applicant.country,
        "Application Status": applicant.status,
        "Pipeline Stage": applicant.pipeline_stage,
        "Applicant Rating": applicant.applicant_rating,
        "Cover Letter": applicant.cover_letter,
        "Notes": applicant.notes,
    }

    profile = "\n".join(
        f"{key}: {value}"
        for key, value in applicant_data.items()
        if value
    )

    if not profile:
        frappe.throw(_("No applicant profile information is available to summarize."))

    prompt = f"""
You are an experienced recruitment assistant.
Analyze the applicant information below and create a professional,
clear and concise candidate summary.

Include:
1. Candidate overview
2. Relevant skills or experience mentioned
3. Potential strengths
4. Missing information or areas to verify
5. Suggested interview focus areas

Do not invent qualifications, skills, or experience.
Clearly distinguish known information from missing information.

Applicant information:
{profile}
"""

    messages = [
        {
            "role": "system",
            "content": "You are a careful and professional recruitment assistant."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    groq_key = frappe.conf.get("groq_api_key")
    openrouter_key = frappe.conf.get("openrouter_api_key")

    # Try Groq first.
    if groq_key:
        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {groq_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "openai/gpt-oss-120b",
                    "messages": messages,
                    "temperature": 0.3,
                },
                timeout=45,
            )
            response.raise_for_status()
            summary = response.json()["choices"][0]["message"]["content"].strip()

            if summary:
                applicant.ai_resume_summary = summary
                applicant.save()
                return {"success": True, "provider": "Groq", "summary": summary}

        except (requests.RequestException, KeyError, IndexError, ValueError):
            frappe.log_error(title="Groq Resume Summary Failed", message=frappe.get_traceback())

    # Fallback: use OpenRouter with the same prompt.
    if openrouter_key:
        try:
            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {openrouter_key}",
                    "Content-Type": "application/json",
                    "X-Title": "Cynaris Interview Tracker",
                },
                json={
                    "model": "meta-llama/llama-3.3-70b-instruct",
                    "messages": messages,
                    "temperature": 0.3,
                },
                timeout=45,
            )
            response.raise_for_status()
            summary = response.json()["choices"][0]["message"]["content"].strip()

            if summary:
                applicant.ai_resume_summary = summary
                applicant.save()
                return {"success": True, "provider": "OpenRouter", "summary": summary}

        except (requests.RequestException, KeyError, IndexError, ValueError):
            frappe.log_error(title="OpenRouter Resume Summary Failed", message=frappe.get_traceback())

    frappe.throw(
        _("AI summary generation failed. Please check the AI provider configuration "
          "and try again.")
    )
