
import json
import csv
from pathlib import Path
from datetime import datetime


# Data storage location
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "documents.json"
CSV_FILE = BASE_DIR / "document_report.csv"

DATA_DIR.mkdir(exist_ok=True)

STATUSES = ["Draft", "Submitted", "Under Review", "Approved", "Rejected"]


class Document:
    def __init__(
        self, doc_number, name, revision, version,
        submission_date, consultant, status,
        comments="", approval="Pending"
    ):
        self.doc_number = doc_number
        self.name = name
        self.revision = revision
        self.version = version
        self.submission_date = submission_date
        self.consultant = consultant
        self.status = status
        self.comments = comments
        self.approval = approval
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.updated_at = self.created_at

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(data):
        document = Document(
            data["doc_number"],
            data["name"],
            data["revision"],
            data["version"],
            data["submission_date"],
            data["consultant"],
            data["status"],
            data.get("comments", ""),
            data.get("approval", "Pending")
        )
        document.created_at = data.get("created_at", "")
        document.updated_at = data.get("updated_at", "")
        return document


class DocumentManager:

    def __init__(self):
        self.documents = []
        self.load_documents()

    def load_documents(self):
        if DATA_FILE.exists():
            try:
                with open(DATA_FILE, "r") as file:
                    data = json.load(file)
                    self.documents = [
                        Document.from_dict(item) for item in data
                    ]
            except (json.JSONDecodeError, KeyError, TypeError) as error:
                print("Error loading saved data:", error)
                self.documents = []

    def save_documents(self):
        with open(DATA_FILE, "w") as file:
            json.dump(
                [doc.to_dict() for doc in self.documents],
                file,
                indent=4
            )

    def find_document(self, doc_number):
        for doc in self.documents:
            if doc.doc_number.lower() == doc_number.lower():
                return doc
        return None

    def add_document(self):
        print("\n--- ADD NEW DOCUMENT ---")

        doc_number = input("Document Number: ").strip()

        if not doc_number:
            print("Document number cannot be empty.")
            return

        if self.find_document(doc_number):
            print("Document number already exists!")
            return

        name = input("Document Name: ").strip()
        revision = input("Revision: ").strip()
        version = input("Version: ").strip()
        submission_date = input("Submission Date (YYYY-MM-DD): ").strip()
        consultant = input("Consultant Name: ").strip()

        try:
            datetime.strptime(submission_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")
            return

        status = input("Status (Draft/Submitted/Under Review/Approved/Rejected): ").strip().title()

        if status not in STATUSES:
            print("Invalid status!")
            return

        comments = input("Comments: ").strip()

        document = Document(
            doc_number, name, revision, version,
            submission_date, consultant, status, comments
        )

        self.documents.append(document)
        self.save_documents()

        print("\nDocument added successfully!")

    def view_documents(self):
        print("\n--- ALL DOCUMENTS ---")

        if not self.documents:
            print("No documents found.")
            return

        for doc in self.documents:
            self.display_document(doc)

    def display_document(self, doc):
        print("-" * 45)
        print("Document Number :", doc.doc_number)
        print("Document Name   :", doc.name)
        print("Revision        :", doc.revision)
        print("Version         :", doc.version)
        print("Submission Date :", doc.submission_date)
        print("Consultant      :", doc.consultant)
        print("Status          :", doc.status)
        print("Comments        :", doc.comments)
        print("Approval        :", doc.approval)
        print("Created At      :", doc.created_at)
        print("Updated At      :", doc.updated_at)

    def search_document(self):
        doc_number = input("\nEnter Document Number: ").strip()
        doc = self.find_document(doc_number)

        if doc:
            self.display_document(doc)
        else:
            print("Document not found.")

    def update_document(self):
        doc_number = input("\nEnter Document Number to update: ").strip()
        doc = self.find_document(doc_number)

        if not doc:
            print("Document not found.")
            return

        print("Leave a field blank to keep its current value.")

        doc.name = input(f"Name [{doc.name}]: ").strip() or doc.name
        doc.revision = input(f"Revision [{doc.revision}]: ").strip() or doc.revision
        doc.version = input(f"Version [{doc.version}]: ").strip() or doc.version
        doc.consultant = input(f"Consultant [{doc.consultant}]: ").strip() or doc.consultant
        doc.comments = input(f"Comments [{doc.comments}]: ").strip() or doc.comments

        new_date = input(f"Submission Date [{doc.submission_date}]: ").strip()

        if new_date:
            try:
                datetime.strptime(new_date, "%Y-%m-%d")
                doc.submission_date = new_date
            except ValueError:
                print("Invalid date. Keeping the previous date.")

        doc.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.save_documents()
        print("Document updated successfully!")

    def change_status(self):
        doc_number = input("\nEnter Document Number: ").strip()
        doc = self.find_document(doc_number)

        if not doc:
            print("Document not found.")
            return

        print("\nAvailable Statuses:")
        for status in STATUSES:
            print("-", status)

        new_status = input("Enter New Status: ").strip().title()

        if new_status not in STATUSES:
            print("Invalid status!")
            return

        doc.status = new_status

        if new_status == "Approved":
            doc.approval = "Approved"
        elif new_status == "Rejected":
            doc.approval = "Rejected"
        else:
            doc.approval = "Pending"

        doc.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.save_documents()
        print("Status updated successfully!")

    def delete_document(self):
        doc_number = input("\nEnter Document Number to delete: ").strip()
        doc = self.find_document(doc_number)

        if not doc:
            print("Document not found.")
            return

        confirm = input("Are you sure you want to delete? (yes/no): ").lower()

        if confirm == "yes":
            self.documents.remove(doc)
            self.save_documents()
            print("Document deleted successfully!")
        else:
            print("Deletion cancelled.")

    def view_pending_documents(self):
        print("\n--- PENDING DOCUMENTS ---")

        pending = [
            doc for doc in self.documents
            if doc.status not in ["Approved", "Rejected"]
        ]

        if not pending:
            print("No pending documents.")
            return

        for doc in pending:
            self.display_document(doc)

    def summary_report(self):
        print("\n--- DOCUMENT SUMMARY REPORT ---")
        print("Total Documents:", len(self.documents))

        for status in STATUSES:
            count = sum(
                1 for doc in self.documents
                if doc.status == status
            )
            print(f"{status}: {count}")

    def export_csv(self):
        if not self.documents:
            print("No documents available to export.")
            return

        fieldnames = [
            "doc_number", "name", "revision", "version",
            "submission_date", "consultant", "status",
            "comments", "approval", "created_at", "updated_at"
        ]

        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for doc in self.documents:
                writer.writerow(doc.to_dict())

        print("CSV report exported successfully!")
        print("File location:", CSV_FILE)


def main():

    manager = DocumentManager()

    while True:

        print("\n====================================")
        print(" DOCUMENT TRACKING MANAGEMENT SYSTEM")
        print("====================================")
        print("1. Add Document")
        print("2. View All Documents")
        print("3. Search Document")
        print("4. Update Document")
        print("5. Change Document Status")
        print("6. Delete Document")
        print("7. View Pending Documents")
        print("8. Summary Report")
        print("9. Export CSV Report")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            manager.add_document()

        elif choice == "2":
            manager.view_documents()

        elif choice == "3":
            manager.search_document()

        elif choice == "4":
            manager.update_document()

        elif choice == "5":
            manager.change_status()

        elif choice == "6":
            manager.delete_document()

        elif choice == "7":
            manager.view_pending_documents()

        elif choice == "8":
            manager.summary_report()

        elif choice == "9":
            manager.export_csv()

        elif choice == "0":
            print("Thank you for using Document Tracking System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
