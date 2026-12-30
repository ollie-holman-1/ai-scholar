class SummaryMixin:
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