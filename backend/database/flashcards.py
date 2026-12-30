from models import FlashcardUpdate, FlashcardList
import sqlite3

# Mixin class holds flashcard methods

class FlashcardMixin:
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