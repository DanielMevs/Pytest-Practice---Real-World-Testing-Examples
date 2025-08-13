import sqlite3
import pytest


@pytest.fixture()
def get_user_data():
    return [(59, 1.0),
            (58, 1.0),
            (57, 1.0),
            (56, 1.0),
            (55, 1.0)]


@pytest.fixture()
def db_connection():
    """Create database connection"""
    conn = sqlite3.connect('../Chinook_Sqlite.sqlite')
    yield conn
    conn.close()


def get_top_customers_by_avg_purchases(connection, limit=5):
    query = f'''SELECT CustomerId, AVG(daily_count) AS avg_purchases_per_day
            FROM (
                SELECT CustomerId, InvoiceDate, COUNT(*) AS daily_count
                FROM Invoice
                GROUP BY CustomerId, InvoiceDate
            )
            GROUP BY CustomerId
            ORDER BY avg_purchases_per_day DESC
            LIMIT ?
            ;'''
    cursor = connection.execute(query, (limit,))

    return cursor.fetchall()


def test_get_top_customers(db_connection, get_user_data):
    # Gets top 5 most active shopper by purchases
    result = get_top_customers_by_avg_purchases(db_connection, 5)
    assert result == get_user_data


def test_top_customers_different_limits(db_connection):
    """Test with different limit values"""
    top_3 = get_top_customers_by_avg_purchases(db_connection, 3)
    top_10 = get_top_customers_by_avg_purchases(db_connection, 10)

    assert len(top_3) == 3
    assert len(top_10) == 10
    assert top_3 == top_10[:3]  # Top 3 should be first 3 of top 10


def test_empty_result_handling(db_connection):
    """Test edge cases"""
    # Test with limit 0
    result = get_top_customers_by_avg_purchases(db_connection, 0)
    assert result == []
