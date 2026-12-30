import sqlite3

# Todo:
# Update all get queries to return id for consistency

from models import FlashcardList, FlashcardUpdate, FlashcardTestOptions, FlashcardTestResult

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

            if (method == 'update'):
                results = cursor.rowcount

                connection.commit()

                return results

            connection.commit()

            # Returns the ID of created item
            return cursor.lastrowid
        except sqlite3.Error as e:
            connection.rollback()
            print(f"Error attempting database action: {action}. Error: {e}")
            raise
        finally:
            connection.close()

    # Document Methods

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

    def get_page_from_id(self, page_id):
        page_from_id_data = (page_id,)

        get_page_from_id_query = """
            SELECT * FROM pages
            WHERE id = ?
        """

        return self.query_database(get_page_from_id_query, page_from_id_data, 'Get page from ID', method='select_single')

    # Summary Methods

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

    # Flashcard Methods
    
    def add_flashcard_deck(self, name):
        flashcard_deck_data = (name,)

        add_flashcard_deck_query = """
            INSERT INTO flashcard_deck (name) 
            VALUES (?)
        """

        return self.query_database(add_flashcard_deck_query, flashcard_deck_data, 'Add flashcard deck')

    def delete_flashcard_deck(self, flashcard_deck_id):
        flashcard_deck_data = (flashcard_deck_id, )

        delete_flashcard_deck_query = """
            DELETE FROM flashcard_deck WHERE id = ?
        """

        return self.query_database(delete_flashcard_deck_query, flashcard_deck_data, 'Delete Flashcard Deck', method='update')

    def rename_flashcard_deck(self, flashcard_deck_id, name):
        flashcard_deck_data = (name, flashcard_deck_id)

        rename_flashcard_deck_query = """
            UPDATE flashcard_deck
            SET name = ?
            WHERE id = ?
        """

        return self.query_database(rename_flashcard_deck_query, flashcard_deck_data, 'Rename Flashcard Deck', method='update')

    def get_all_flashcard_decks(self):
        # This query selects all flashcard decks as well as flashcards with matching ids
        # Data returned as rows, so grouped together by their id
        # Finally ids are counted
        get_all_flashcard_decks_query = """
            SELECT flashcard_deck.*, COUNT(flashcard.id) AS flashcard_count
            FROM flashcard_deck
            LEFT JOIN flashcard
            ON flashcard_deck.id = flashcard.flashcard_deck_id
            GROUP BY flashcard_deck.id
        """

        return self.query_database(get_all_flashcard_decks_query, (), 'Get all flashcard decks', method='select_multiple')

    # Checks if flashcard deck exists or not
    def get_flashcard_deck(self, flashcard_deck_id):
        flashcard_deck_data = (flashcard_deck_id,)

        get_flashcard_deck_query = """
            SELECT * FROM flashcard_deck WHERE id = ?
        """

        return self.query_database(
            get_flashcard_deck_query, 
            flashcard_deck_data, 
            'Flashcard deck exists', 
            method='select_single'
            )
    
    def add_flashcard(self, flashcard_deck_id, question, answer):
        add_flashcard_data = (flashcard_deck_id, question, answer)

        add_flashcard_query = """
            INSERT INTO flashcard (flashcard_deck_id, question, answer)
            VALUES (?, ?, ?)
        """

        return self.query_database(add_flashcard_query, add_flashcard_data, 'Add flashcard')

    def delete_flashcard(self, flashcard_id):
            flashcard_data = (flashcard_id, )
    
            delete_flashcard_query = """
                DELETE FROM flashcard WHERE id = ?
            """
    
            return self.query_database(delete_flashcard_query, flashcard_data, 'Delete Flashcard', method='update')

    def edit_flashcard(self, flashcard_id, flashcard_changes: FlashcardUpdate):
            # Edits inputted in Pydantic form 
            # { question: "question", answer: "answer" } 

            # Dynamically creates the SET string of query based on what data is provided
            changes = flashcard_changes.model_dump(exclude_unset=True)
            set_string = ", ".join(f"{field} = ?" for field in changes)

            # Creates the params from the flashcard changes data
            edit_flashcard_data = (*changes.values(), flashcard_id)
    
            edit_flashcard_query = f"""
                UPDATE flashcard
                SET {set_string}
                WHERE id = ?
            """
    
            return self.query_database(edit_flashcard_query, edit_flashcard_data, 'Edit Flashcard', method='update')
    

    # Adds multiple flashcards. 
    # TODO: Potentially makes add_flashcard and add_flashcard_source redundant
    def add_multiple_flashcards(self, flashcard_deck_id, page_id, flashcards: FlashcardList):
        connection = self.connect();

        add_flashcard_query = """
            INSERT INTO flashcard (flashcard_deck_id, question, answer)
            VALUES (?, ?, ?)
        """

        add_flashcard_source_query = """
            INSERT INTO flashcard_source (flashcard_id, page_id)
            VALUES (?, ?)
        """

        new_flashcard_list = []

        try:
            cursor = connection.cursor()

            # Loop through flashcards, make an entry per flashcard
            for flashcard in flashcards.flashcards:
                add_flashcard_data = (flashcard_deck_id, flashcard.question, flashcard.answer)

                cursor.execute(add_flashcard_query, add_flashcard_data)

                # Retrieve and add new flashcard id to the source table
                new_flashcard_id = cursor.lastrowid
                cursor.execute(add_flashcard_source_query, (new_flashcard_id, page_id))

                new_flashcard = {
                    "id": new_flashcard_id,
                    "question": flashcard.question,
                    "answer": flashcard.answer
                }

                new_flashcard_list.append(new_flashcard)

            connection.commit()

            return new_flashcard_list
        except sqlite3.Error as e:
            connection.rollback()
            print(f"Error committing changes to the database: {e}")
            raise
        finally:
            connection.close()

    def get_flashcards_from_deck(self, flashcard_deck_id):
        flashcard_from_deck_data = (flashcard_deck_id,)

        get_flashcard_from_deck_query = """
            SELECT * FROM flashcard 
            WHERE flashcard_deck_id = ?
        """

        return self.query_database(get_flashcard_from_deck_query, flashcard_from_deck_data, 'Get all flashcards from deck', method='select_multiple')

    def add_flashcard_source(self, flashcard_id, page_id):
        flashcard_source_data = (flashcard_id, page_id)

        add_flashcard_source_query = """
            INSERT INTO flashcard_source (flashcard_id, page_id)
            VALUES (?, ?)
        """

        self.query_database(add_flashcard_source_query, flashcard_source_data, 'Add flashcard source')

    def get_flashcard_source(self, page_id):
        get_flashcard_source_data = (page_id,)

        get_flashcard_source_query = """
            SELECT * FROM flashcard_source WHERE page_id = ?
        """

        return self.query_database(get_flashcard_source_query, get_flashcard_source_data, 'Get flashcard source', method='select_multiple')

    # Flashcard Tests

    # Creates a flashcard test session
    def create_flashcard_test_session(self, options: FlashcardTestOptions, session_id):
        # Split options into a dictionary
        flashcard_test_options = options.model_dump(exclude_unset=True)

        question_count = flashcard_test_options["question_count"]

        # Determine if deckId is given
        has_deck_id = "deckId" in flashcard_test_options

        # Constructs param list and where string depending on deckId
        get_flashcard_params = (*flashcard_test_options["deckId"], question_count) if has_deck_id else (question_count,)
        where_string = f"WHERE flashcard_deck_id in ({', '.join('?' for _ in flashcard_test_options["deckId"])})" if has_deck_id else ""

        # Constructs queries
        get_flashcard_query = f"""
            SELECT id
            FROM flashcard
            {where_string}
            ORDER BY RANDOM()
            LIMIT ?
        """

        add_flashcard_test_item_query = """
            INSERT INTO flashcard_test_item (session_id, flashcard_id, position)
            VALUES (?, ?, ?)
        """

        create_flashcard_test_session_query = """
            INSERT INTO flashcard_test_sessions (id, question_count)
            VALUES (?, ?)
        """

        connection = self.connect()

        try:
            cursor = connection.cursor()

            # Return the randomly selected flashcards.
            flashcards = cursor.execute(get_flashcard_query, get_flashcard_params).fetchall()

            # Return quickly if no flashcards found for query
            # No need to insert into DB otherwise
            if not flashcards:
                return 0

            # Create session
            cursor.execute(create_flashcard_test_session_query, (session_id, len(flashcards)))
            

            # Use execute many to populate flashcard test items
            params = [
                (session_id, flashcard["id"], position)
                for position, flashcard in enumerate(flashcards)
            ]

            # Add flashcards
            cursor.executemany(add_flashcard_test_item_query, params)

            connection.commit()

            return len(flashcards)
        except sqlite3.Error as e:
            connection.rollback()
            print(f"Error committing changes to the database: {e}")
            raise
        finally:
            connection.close()

    def get_flashcards_for_test(self, session_id):
        params = (session_id,)

        query = """
            SELECT *
            FROM flashcard_test_item
            INNER JOIN flashcard
                ON flashcard_test_item.flashcard_id = flashcard.id
            WHERE flashcard_test_item.session_id = ?
            ORDER BY flashcard_test_item.position ASC;
        """

        return self.query_database(query, params, 'Get flashcard test item', method='select_multiple')

    # Adds a flashcard test result and closes session if complete
    def submit_flashcard_test_result(self, session_id, flashcard_id, result: FlashcardTestResult):
        params = (result.result, result.response_time_ms, session_id, flashcard_id)

        # Updates the flashcard item with matching session_Id, flashcard_id and null result to prevent overwriting
        query = """
            UPDATE flashcard_test_item
            SET result = ?, response_time_ms = ?, answered_at = CURRENT_TIMESTAMP
            WHERE session_id = ? AND flashcard_id = ? AND result IS NULL
        """

        # Finishes the session if all flashcards answered
        complete_session = """
            UPDATE flashcard_test_sessions
            SET completed_at = CURRENT_TIMESTAMP
            WHERE id = ?
            AND completed_at IS NULL
            AND NOT EXISTS (
                SELECT 1
                FROM flashcard_test_item
                WHERE session_id = ?
                AND result IS NULL
            )
        """

        connection = self.connect()
        
        try:
            cursor = connection.cursor()

            # Adds a flashcard result
            cursor.execute(query, params)

            updated_rows = cursor.rowcount

            if updated_rows == 0:
                connection.rollback()
                return 0

            # Complete the session if no unanswered flashcards remain
            cursor.execute(complete_session, (session_id, session_id))

            connection.commit()

            return updated_rows

        except sqlite3.Error as e:
            connection.rollback()
            print(f"Error committing changes to the database: {e}")
            raise

        finally:
            connection.close()
            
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

            CREATE TABLE IF NOT EXISTS flashcard_deck (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL COLLATE NOCASE UNIQUE CHECK (length(trim(name)) > 0),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS flashcard (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                flashcard_deck_id INTEGER NOT NULL,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,

                FOREIGN KEY (flashcard_deck_id) REFERENCES flashcard_deck(id)
                    ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS flashcard_source (
                flashcard_id INTEGER NOT NULL,
                page_id INTEGER NOT NULL,

                PRIMARY KEY (flashcard_id, page_id),

                FOREIGN KEY (flashcard_id) REFERENCES flashcard(id) ON DELETE CASCADE,     
                FOREIGN KEY (page_id) REFERENCES pages(id) ON DELETE CASCADE      
            );

            CREATE TABLE IF NOT EXISTS flashcard_test_sessions (
                id TEXT PRIMARY KEY,

                started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                completed_at TIMESTAMP DEFAULT NULL,

                question_count INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS flashcard_test_item (
                session_id TEXT NOT NULL,
                flashcard_id INTEGER NOT NULL,
                position INTEGER NOT NULL,

                result BOOLEAN DEFAULT NULL,
                response_time_ms INTEGER DEFAULT NULL,
                answered_at TIMESTAMP DEFAULT NULL,

                PRIMARY KEY (session_id, flashcard_id),

                FOREIGN KEY (session_id) REFERENCES flashcard_test_sessions(id) ON DELETE CASCADE,
                FOREIGN KEY (flashcard_id) REFERENCES flashcard(id) ON DELETE CASCADE
            );
            """)

            connection.commit()
        except sqlite3.Error as e:
            connection.rollback()
            print(f"Error committing changes to the database: {e}")
            raise
        finally:
            connection.close()