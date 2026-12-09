from __future__ import annotations

import frappe
from frappe.model.document import Document
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name


class ComplianceRemediation(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="COMP6-", digits=5)
	def validate(self):
		if self.exception and not frappe.db.exists("Compliance Exception", self.exception):
			frappe.throw(frappe._("Invalid Exception."))

