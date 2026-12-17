
frappe.listview_settings["Job Applicant"] = {
    add_fields: ["pipeline_stage"],

    get_indicator: function (doc) {
        const stage = doc.pipeline_stage || "Screening";

        const colors = {
            "Screening": "blue",
            "Technical Round 1": "orange",
            "Technical Round 2": "orange",
            "HR Round": "purple",
            "Offered": "green",
            "Rejected": "red"
        };

        return [
            __(stage),
            colors[stage] || "grey",
            "pipeline_stage,=," + stage
        ];
    }
};
