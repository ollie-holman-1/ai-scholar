import sqlite3
from models import IndexStatus

class DocumentMixin:
    def get_all_documents(self):
        get_all_documents_query = """
            SELECT * FROM documents
        """

        return self.query_database(get_all_documents_query, (), 'Get all documents', method='select_multiple')

    # Retreives a document
    def get_document(self, document_id):
        document_data = (str(document_id),)

        get_document_query = """
            SELECT * FROM documents WHERE id = ?
        """

        return self.query_database(get_document_query, document_data, 'Get document', method='select_single')

    # Import document and its pages in one go
    def import_document(self, document_dict):
        # Splits dictionary into variables for readability
        document_id, name, path, page_count, file_type = document_dict["id"], document_dict["name"], document_dict["path"], document_dict["page_count"], document_dict["file_type"]
        document_pages = document_dict["pages"]

        # Holds data for pending queries
        document_data = (str(document_id), name, path, page_count, file_type)
        document_page_data = []

        # Constructs page data list
        for page in document_pages:
            document_page_data.append((
                str(document_id),
                page["page_number"],
                page["text"]
            ))

        # Builds the document queries
        add_document_query = """
            INSERT INTO documents (id, name, path, page_count, file_type)
            VALUES (?, ?, ?, ?, ?)
        """

        add_document_page_query = """
            INSERT INTO pages (document_id, page_number, text) 
            VALUES (?, ?, ?)
        """

        # Performs the queries in one go (documents should not be uploaded without their pages)

        connection = self.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(add_document_query, document_data)
            cursor.executemany(add_document_page_query, document_page_data)

            connection.commit()
        except sqlite3.Error as e:
            connection.rollback()

            print(f"Error while uploading document pages. Error: {e}")

            raise
        finally:
            connection.close()

    def get_document_index_status(self, document_id):
        params = (document_id,)

        query = """
            SELECT index_status FROM documents
            WHERE id = ?
        """

        return self.query_database(query, params, "Get document index status", method="select_single")

    def update_document_index_status(self, document_id, status: IndexStatus):
        params = (status, document_id)

        query = """
            UPDATE documents
            SET index_status = ?
            WHERE id = ?
        """

        return self.query_database(query, params, "Update document index status", method="update")

    def get_document_page_ids(self, document_id):
        params = (document_id,)

        query = """
            SELECT id FROM pages
            WHERE document_id = ?
            ORDER BY pages.page_number ASC
        """

        return self.query_database(query, params, "Get document page ids", method="select_multiple")

    # Add document page
    def add_document_page(self, document_id, page_number, text): 
        document_page_data = (str(document_id), page_number, text)

        add_document_page_query = """
            INSERT INTO pages (document_id, page_number, text) 
            VALUES (?, ?, ?)
        """

        self.query_database(add_document_page_query, document_page_data, 'Add document page')

    # Get a single document
    def get_document_page(self, document_id, page_number):
        document_page_data = (str(document_id), page_number)

        get_document_page_query = """
            SELECT * FROM pages 
            WHERE document_id = ? AND page_number = ?
        """

        return self.query_database(get_document_page_query, document_page_data, 'Get single document page', method='select_single')

    def get_page_from_id(self, page_id):
        page_from_id_data = (page_id,)

        get_page_from_id_query = """
            SELECT * FROM pages
            WHERE id = ?
        """

        return self.query_database(get_page_from_id_query, page_from_id_data, 'Get page from ID', method='select_single')

    def get_all_page_ids(self):
        query = """
            SELECT id FROM pages
        """

        return self.query_database(query, (), "Get all page ids", method="select_multiple")