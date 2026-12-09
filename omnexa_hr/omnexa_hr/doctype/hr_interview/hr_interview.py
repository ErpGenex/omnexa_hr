from frappe.model.document import Document
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name, ensure_simple_doc_name


class HRInterview(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="IVW-", date_field="interview_date", digits=5)
	pass
