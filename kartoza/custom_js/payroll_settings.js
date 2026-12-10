frappe.ui.form.on("Payroll Settings", {
	setup(frm) {
		// SDL is paid in the company currency, so offer only bank accounts in that currency
		frm.set_query("sdl_payment_bank_account", () => ({
			query: "kartoza.custom_py.payroll_entry.sdl_bank_account_query",
		}));
	},
});
