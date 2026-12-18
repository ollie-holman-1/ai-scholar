from database import Database
import uuid

# Testing File for Database

db = Database("test.db")

single_uuid = uuid.uuid4()

# Simple Document Test
# Allows only unique UUID, non-empty name (pass)
# db.add_document(
#     single_uuid,
#     '',
#     'pdfs/test.pdf',
#     10,
#     "pdf"
# )

# Retreive Document Test
# document = db.get_document('c8ced8f6-280a-49d1-9ee4-9f61377fe8f2')
# print(document["name"])

# Add Page Test
# Foreign key passed (foreign key passed)
# db.add_document_page('c8ced8f6-280a-49d1-9ee4-9f6137fe8f2', 10, 'This here is a test page')

# Get Single Page Test
# Works with valid UUID, fails with invalid, fails with invalid page number
# Improve errors
# single_page = db.get_document_page('c8ced8f6-280a-49d1-9ee4-9f61377fe8f2', 11)
# print(single_page["text"])

# Add Summary Test:
# Works to add to valid page id
# Doesnt work adding to invalid page id
# db.add_summary(2, 'Summary of the page with ID 2')

# Get Summary Test:
# Returns correct summary with ID
# Returns error when ID doesn't match
# summary = db.get_summary(3)
# print(summary["summary"])

