from __future__ import annotations

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, getdate, today


class HRDesignation(Document):
	def validate(self):
		if not (self.designation_name or "").strip():
			frappe.throw(_("Designation Name is required."), title=_("HR Designation"))
