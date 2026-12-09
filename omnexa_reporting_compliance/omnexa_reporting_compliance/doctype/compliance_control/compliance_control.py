from __future__ import annotations

import frappe
from frappe.model.document import Document
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name


class ComplianceControl(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="COMP3-", digits=5)
	def validate(self):
		if self.company and not frappe.db.exists("Company", self.company):
			frappe.throw(frappe._("Invalid Company."))

