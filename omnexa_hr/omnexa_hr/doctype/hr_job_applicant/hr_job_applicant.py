import frappe
from frappe.model.document import Document
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name, ensure_simple_doc_name


class HRJobApplicant(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="APP-", digits=5)
	pass
