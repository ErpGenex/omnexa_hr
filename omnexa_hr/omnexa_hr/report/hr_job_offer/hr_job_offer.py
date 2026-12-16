# Auto-generated standard list report (audit gap closure)
import frappe
from frappe import _


def execute(filters=None):
	filters = frappe._dict(filters or {})
	columns = [{"label": "HR Job Offer", "fieldname": "name", "fieldtype": "Link", "options": "HR Job Offer", "width": "180px"}, {"label": "Naming Series", "fieldname": "naming_series", "fieldtype": "Select", "width": "140px", "options": "HRO-.YYYY.-.####"}, {"label": "Job Applicant", "fieldname": "job_applicant", "fieldtype": "Link", "width": "140px", "options": "HR Job Applicant"}, {"label": "Job Title", "fieldname": "job_title", "fieldtype": "Data", "width": "140px"}, {"label": "Designation", "fieldname": "designation", "fieldtype": "Link", "width": "140px", "options": "HR Designation"}, {"label": "Company", "fieldname": "company", "fieldtype": "Link", "width": "140px", "options": "Company"}, {"label": "Branch", "fieldname": "branch", "fieldtype": "Link", "width": "140px", "options": "Branch"}, {"label": "Activity", "fieldname": "activity", "fieldtype": "Link", "width": "140px", "options": "Activity"}, {"label": "Status", "fieldname": "status", "fieldtype": "Select", "width": "140px", "options": "Draft\nSent\nAccepted\nRejected\nWithdrawn\nExpired"}, {"label": "Status", "fieldname": "docstatus", "fieldtype": "Data", "width": "90px"}]
	fields = [c["fieldname"] for c in columns if c["fieldname"] != "docstatus"] + ["docstatus"]
	conditions = []
	if True and filters.get("company"):
		conditions.append("company = %(company)s")
	if True and filters.get("branch"):
		conditions.append("branch = %(branch)s")
	date_field = "offer_date"
	if date_field and filters.get("from_date") and filters.get("to_date"):
		conditions.append(date_field + " BETWEEN %(from_date)s AND %(to_date)s")
	where = (" WHERE " + " AND ".join(conditions)) if conditions else ""
	data = frappe.db.sql(
		"SELECT " + ", ".join("`" + f + "`" for f in fields) + " FROM `tabHR Job Offer`" + where + " ORDER BY creation DESC",
		filters, as_dict=True,
	)
	for row in data:
		row["docstatus"] = {0:"Draft",1:"Submitted",2:"Cancelled"}.get(row.get("docstatus"), row.get("docstatus"))
	return columns, data
