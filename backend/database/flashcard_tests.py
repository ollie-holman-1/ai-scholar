import sqlite3
from models import FlashcardTestResult, FlashcardTestOptions

class FlashcardTestMixin:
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