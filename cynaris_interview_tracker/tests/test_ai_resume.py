
import unittest
from unittest.mock import patch

from cynaris_interview_tracker.api.ai_resume import generate_resume_summary


class TestAIResume(unittest.TestCase):

    def test_missing_applicant_id(self):
        with self.assertRaises(Exception):
            generate_resume_summary(None)

    @patch("cynaris_interview_tracker.api.ai_resume.frappe")
    def test_missing_profile_information(self, mock_frappe):
        mock_frappe.throw.side_effect = Exception(
            "No applicant profile information"
        )

        applicant = mock_frappe.get_doc.return_value

        for field in [
            "applicant_name",
            "job_title",
            "designation",
            "country",
            "status",
            "pipeline_stage",
            "applicant_rating",
            "cover_letter",
            "notes",
        ]:
            setattr(applicant, field, None)

        with self.assertRaises(Exception):
            generate_resume_summary("TEST-001")


if __name__ == "__main__":
    unittest.main()
