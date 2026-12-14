from __future__ import annotations

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, getdate, today


class HRJobOffer(Document):
	def validate(self):
		if self.valid_until and self.offer_date and getdate(self.valid_until) < getdate(self.offer_date):
			frappe.throw(_("Valid Until cannot be before Offer Date."), title=_("HR Job Offer"))
		if self.status == "Expired" and self.docstatus == 1:
			frappe.throw(_("An expired offer cannot be submitted."), title=_("HR Job Offer"))
		if self.job_applicant and not self.job_title:
			self.job_title = frappe.db.get_value("HR Job Applicant", self.job_applicant, "job_title") or ""

	def on_submit(self):
		if self.job_applicant:
			frappe.db.set_value("HR Job Applicant", self.job_applicant, "status", "Offer")
