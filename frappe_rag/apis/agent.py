import frappe
from ..utils.response import api_response
from pathlib import Path
from ..utils.agent import agent_chat



@frappe.whitelist(methods=["POST"], allow_guest=False)
def call_agent(user_query):
    try:
        chat_response=agent_chat(user_query=user_query)
        return api_response(
            data={"response":chat_response},
            message="Response",
            success=True,
            http_status=201
        )

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Failed to get a response ")
        return api_response(
            data=None,
            message=f"{e}",
            success=False,
            http_status=500
        )