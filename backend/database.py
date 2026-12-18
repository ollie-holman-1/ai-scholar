import sqlite3

class Database:
    def __init__(self, db_file):
        self.db_file = db_file
        
        self.create_tables()

    # Connection Helper
    # Outside of __init__ to assist with future async calls
    def connect(self):
        conn = sqlite3.connect(self.db_file)

        # Allows foreign key support
        conn.execute("PRAGMA foreign_keys = ON")

        # Formats returned data as rows so can be accessed similar to JSON 
        # e.g document["name"]
        conn.row_factory = sqlite3.Row
        return conn

    # Abstract query function
    def query_database(self, query, data=(), action='Default action', method='insert'):
        connection = self.connect()

        try:
            cursor = connection.cursor()

            cursor.execute(query, data)

            if (method == 'select_single'):
                results = cursor.fetchone()

                return results

            if (method == 'select_multiple'):
                results = cursor.fetchall()

                return results;

            connection.commit()
        except sqlite3.Error as e:
            connection.rollback()
            print(f"Error attempting database action: {action}. Error: {e}")
            raise
        finally:
            connection.close()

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

    def add_summary(self, page_id, summary):
        summary_data = (page_id, summary)
        
        add_summary_query = """
            INSERT INTO summaries (page_id, summary)
            VALUES (?, ?)
        """

        self.query_database(add_summary_query, summary_data, 'Add summary to page')

    # Get summary from page id
    def get_summary(self, page_id):
        summary_data = (page_id,)

        get_summary_query = """
            SELECT * FROM summaries
            WHERE page_id = ?
        """

        return self.query_database(get_summary_query, summary_data, 'Get summary from page', method='select_single')

    # Creates the tables needed for the application
    def create_tables(self):
        connection = self.connect()

        try:
            cursor = connection.cursor()

            cursor.executescript("""
            CREATE TABLE IF NOT EXISTS documents (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL CHECK (length(trim(name)) > 0),
                path TEXT NOT NULL,
                page_count INTEGER NOT NULL,
                file_type TEXT NOT NUll,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS pages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id TEXT NOT NULL,
                page_number INTEGER NOT NULL,
                text TEXT NOT NULL,

                FOREIGN KEY (document_id) REFERENCES documents(id)
                    ON DELETE CASCADE,
                UNIQUE (document_id, page_number)
            );

            CREATE TABLE IF NOT EXISTS summaries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                page_id INTEGER NOT NULL,
                summary TEXT NOT NULL,

                FOREIGN KEY (page_id) REFERENCES pages(id)
                    ON DELETE CASCADE,

                UNIQUE (page_id)
            );
            """)

            connection.commit()
        except sqlite3.Error as e:
            connection.rollback()
            print(f"Error committing changes to the database: {e}")
            raise
        finally:
            connection.close()