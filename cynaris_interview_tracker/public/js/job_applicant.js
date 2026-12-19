frappe.ui.form.on("Job Applicant", {
    refresh(frm) {
        if (frm.is_new()) return;

        frm.add_custom_button(__("Generate AI Summary"), function () {
            frappe.call({
                method: "cynaris_interview_tracker.api.ai_resume.generate_resume_summary",
                args: {
                    applicant_id: frm.doc.name
                },
                freeze: true,
                freeze_message: __("Generating AI summary..."),
                callback(r) {
                    if (r.message && r.message.success) {
                        frm.set_value("ai_resume_summary", r.message.summary);
                        frappe.show_alert({
                            message: __("AI summary generated using {0}", [r.message.provider]),
                            indicator: "green"
                        });
                    }
                }
            });
        });
    }
});
