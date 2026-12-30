import pytest
from database import Database

# Creates a test database to be used to test features 
# Every test will receive a fresh database 
@pytest.fixture
def db(tmp_path):
    database_path = tmp_path / "test.db"

    return Database(database_path)