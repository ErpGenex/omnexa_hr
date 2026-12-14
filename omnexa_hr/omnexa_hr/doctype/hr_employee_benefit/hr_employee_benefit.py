from __future__ import annotations

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, getdate, today


class HREmployeeBenefit(Document):
	def validate(self):
		if self.end_date and self.start_date and getdate(self.end_date) < getdate(self.start_date):
			frappe.throw(_("End Date cannot be before Start Date."), title=_("HR Employee Benefit"))
		if self.status == "Active" and self.end_date and getdate(self.end_date) < getdate(today()):
			self.status = "Expired"
