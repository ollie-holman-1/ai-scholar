import sqlite3

# Stores the connection and helper methods used throughout the database

class BaseDatabase:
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
                is_index TEXT DEFAULT 'pending',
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

            CREATE TABLE IF NOT EXISTS chunk (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                page_id INTEGER NOT NULL,
                position INTEGER NOT NULL,

                text TEXT NOT NULL,
                embedding_id INTEGER NOT NULL,

                UNIQUE (page_id, position),

                FOREIGN KEY (page_id) REFERENCES pages(id) 
                    ON DELETE CASCADE,

                FOREIGN KEY (embedding_id) REFERENCES embedding(id)
            );

            CREATE TABLE IF NOT EXISTS embedding (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                model TEXT NOT NULL,
                vector TEXT NOT NULL,
                content_hash TEXT NOT NULL,

                UNIQUE (model, content_hash)

            );
            """)

            connection.commit()
        except sqlite3.Error as e:
            connection.rollback()
            print(f"Error committing changes to the database: {e}")
            raise
        finally:
            connection.close()