import frappe

from kartoza.install import make_custom_fields

SDL_BANK_ACCOUNT = "Business Account-62483083293 - FNB"


def execute():
	# patches run before after_migrate creates the field, so create it first
	make_custom_fields()

	if not frappe.db.exists("Bank Account", SDL_BANK_ACCOUNT):
		return
	if frappe.db.get_single_value("Payroll Settings", "sdl_payment_bank_account"):
		return
	frappe.db.set_single_value("Payroll Settings", "sdl_payment_bank_account", SDL_BANK_ACCOUNT)
