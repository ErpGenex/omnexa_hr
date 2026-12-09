from frappe.model.document import Document
from frappe.utils import flt
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name, ensure_simple_doc_name


class HRPayrollEntry(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="PENT-", date_field="payroll_month", digits=5)
	def validate(self):
		self.net_pay = flt(self.basic_salary) + flt(self.allowances) + flt(self.bonus) - flt(self.deductions)
