# Copyright (c) 2026, Omnexa and contributors
# License: MIT. See license.txt

import frappe
from frappe import _
from frappe.model.document import Document

from omnexa_accounting.utils.branch import validate_branch_company

from omnexa_hr.omnexa_hr.payroll.accounting import create_payroll_accrual_journal
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name, ensure_simple_doc_name


class HRPayrollRun(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="PRUN-", date_field="posting_date", digits=5)
	def validate(self):
		validate_branch_company(self)
		self._validate_lines()

	def _validate_lines(self):
		for row in self.lines or []:
			if not row.salary_slip:
				continue
			slip = frappe.db.get_value(
				"HR Salary Slip",
				row.salary_slip,
				["docstatus", "company", "period_start", "period_end"],
				as_dict=True,
			)
			if not slip:
				frappe.throw(_("Row {0}: Salary Slip not found.").format(row.idx), title=_("Payroll Run"))
			if slip.docstatus != 1:
				frappe.throw(_("Row {0}: Salary Slip must be submitted.").format(row.idx), title=_("Payroll Run"))
			if slip.company != self.company:
				frappe.throw(_("Row {0}: Salary Slip company mismatch.").format(row.idx), title=_("Company"))

	def on_submit(self):
		je = create_payroll_accrual_journal(self)
		if je:
			self.db_set("accrual_journal_entry", je, update_modified=False)

	def on_cancel(self):
		je_name = self.accrual_journal_entry
		if not je_name or not frappe.db.exists("Journal Entry", je_name):
			return
		je = frappe.get_doc("Journal Entry", je_name)
		if je.docstatus == 1:
			je.cancel()
		elif je.docstatus == 0:
			je.delete()
