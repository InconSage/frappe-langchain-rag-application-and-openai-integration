import frappe
from ..utils.response import api_response

# ============================================================
# LIST COMPANIES  (GET)
# ============================================================

@frappe.whitelist(methods=["GET"], allow_guest=False)
def list_companies():
    try:
        data = frappe.get_all(
            "Company",
            fields=[
                "name",
                "company_name",
                "default_currency",
                "country",
                "email",
                "phone_no"
            ]
        )

        return api_response(
            data=data,
            message="Fetched companies successfully"
        )

    except Exception:
        frappe.log_error(frappe.get_traceback(), "List Companies Error")
        return api_response(
            data=None,
            message="Failed to fetch companies",
            success=False,
            http_status=500
        )


# ============================================================
# CREATE COMPANY  (POST)
# ============================================================

@frappe.whitelist(methods=["POST"], allow_guest=False)
def create_company(company_name, default_currency=None, country=None, email=None, phone_no=None):
    try:
        # Unique check
        exists = frappe.db.exists("Company", {"company_name": company_name})
        if exists:
            return api_response(
                data=None,
                message="Company already exists",
                success=False,
                http_status=409
            )

        doc = frappe.get_doc({
            "doctype": "Company",
            "company_name": company_name,
            "default_currency": default_currency,
            "country": country,
            "email": email,
            "phone_no": phone_no
        })

        doc.insert(ignore_permissions=True)
        frappe.db.commit()

        return api_response(
            data=doc.as_dict(),
            message="Company created successfully",
            success=True,
            http_status=201
        )

    except Exception:
        frappe.log_error(frappe.get_traceback(), "Create Company Error")
        return api_response(
            data=None,
            message="Failed to create company",
            success=False,
            http_status=500
        )