import pytest
import requests
from unittest.mock import Mock, patch


# Scenario: test a function that fetches user data
def get_user_profile(user_id):
    """
    Fetches user profile from API
    Returns: dict with user data if successful
    Raises: Exception if user not found or API error
    """
    response = requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
    if response.status_code == 200:
        return response.json()
    elif response.status_code == 404:
        raise ValueError(f"User {user_id} not found")
    else:
        raise Exception(f"API Error: {response.status_code}")

# Task: Write comprehensive tests for this function


@pytest.fixture()
def get_successful_user_data():
    return {
        "id": 1,
        "name": "Leanne Graham",
        "username": "Bret",
        "email": "Sincere@april.biz",
        "address": {
            "street": "Kulas Light",
            "suite": "Apt. 556",
            "city": "Gwenborough",
            "zipcode": "92998-3874",
            "geo": {
                "lat": "-37.3159",
                "lng": "81.1496"
            }
        },

    }


# Mock successful response
@patch('requests.get')  # This mocks requests.get
def test_user_successfully_gets_profile(mock_get, get_successful_user_data):
    # Set up the mock response
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = get_successful_user_data
    mock_get.return_value = mock_response

    # Test the function
    result = get_user_profile(1)

    # Assertions
    assert result == get_successful_user_data
    mock_get.assert_called_once_with("https://jsonplaceholder.typicode.com/users/1")


# Mock 404 response
@patch('requests.get')
def test_user_not_found_exception(mock_get):
    # Setup up mock response
    mock_response = Mock()
    mock_response.status_code = 404
    mock_get.return_value = mock_response

    with pytest.raises(ValueError, match="User 1 not found"):
        get_user_profile(1)


# Mock 500 response
@patch('requests.get')
def test_api_server_error(mock_get):
    # Set up mock response
    mock_response = Mock()
    mock_response.status_code = 500
    mock_get.return_value = mock_response

    with pytest.raises(Exception, match="API Error: 500"):
        get_user_profile(1)


# Test multiple invalid user IDs
@pytest.mark.parametrize("user_id", [
    pytest.param("abc", id="non-numerical input"),
    pytest.param(10000, id="invalid user id"),
    pytest.param(-1, id="negative user id")
])
@patch('requests.get')
def test_user_not_found_exception(mock_get, user_id):
    # Set up mock response
    mock_response = Mock()
    mock_response.status_code = 404
    mock_get.return_value = mock_response

    with pytest.raises(ValueError):
        get_user_profile(user_id)
