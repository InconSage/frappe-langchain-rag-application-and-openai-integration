import frappe
from frappe.model.document import Document


class RAGDocuments(Document):

    def on_submit(self):
        if not self.rag_files:
            frappe.throw("❌ No files attached")

        for row in self.rag_files:
            if not row.file:
                continue

            # 📎 Attach field gives URL
            file_doc = frappe.get_doc("File", {"file_url": row.file})

            # 🔥 Convert to physical path
            file_path = file_doc.get_full_path()

            # 🧵 Queue ONE job per file
            frappe.enqueue(
                method="frappe_rag.utils.rag_index.index_single_file",
                queue="long",
                timeout=600,
                is_async=True,
                job_name=f"RAG Index {file_doc.file_name}",
                file_path=file_path
            )

        frappe.msgprint("🧠 All files queued for indexing")
