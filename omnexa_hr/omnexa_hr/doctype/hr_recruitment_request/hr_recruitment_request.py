from frappe.model.document import Document
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name, ensure_simple_doc_name


class HRRecruitmentRequest(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="RCR-", date_field="request_date", digits=5)
	pass
