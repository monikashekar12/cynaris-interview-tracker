
import frappe
from frappe import _


PIPELINE_STAGES = [
    "Screening",
    "Technical Round 1",
    "Technical Round 2",
    "HR Round",
    "Offered",
    "Rejected",
]


@frappe.whitelist()
def update_pipeline_stage(applicant_id, stage):
    """Update the recruitment pipeline stage of a Job Applicant."""

    if not applicant_id:
        frappe.throw(_("Applicant ID is required."))

    if not stage or stage not in PIPELINE_STAGES:
        frappe.throw(_("Invalid pipeline stage."))

    if not frappe.db.exists("Job Applicant", applicant_id):
        frappe.throw(_("Job Applicant {0} does not exist.").format(applicant_id))

    applicant = frappe.get_doc("Job Applicant", applicant_id)
    applicant.check_permission("write")

    applicant.pipeline_stage = stage
    applicant.save()

    return {
        "success": True,
        "message": _("Pipeline stage updated successfully."),
        "applicant_id": applicant.name,
        "pipeline_stage": applicant.pipeline_stage,
    }



@frappe.whitelist()
def get_pipeline_dashboard():
    """Count applicants created today, grouped by pipeline stage."""

    # Require Job Applicant read permission
    if not frappe.has_permission("Job Applicant", "read"):
        frappe.throw(
            _("You do not have permission to view the interview pipeline."),
            frappe.PermissionError
        )

    today = frappe.utils.today()

    results = frappe.db.sql(
        """
        SELECT
            COALESCE(pipeline_stage, 'Screening') AS pipeline_stage,
            COUNT(name) AS applicant_count
        FROM `tabJob Applicant`
        WHERE creation >= %s
          AND creation < DATE_ADD(%s, INTERVAL 1 DAY)
        GROUP BY pipeline_stage
        ORDER BY pipeline_stage
        """,
        (today, today),
        as_dict=True,
    )

    return {
        "date": today,
        "total_applicants": sum(row.applicant_count for row in results),
        "stages": results,
    }
