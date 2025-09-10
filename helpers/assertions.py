from json.decoder import JSONDecodeError


def assert_response_status(response, expected_code):
    assert response.status_code == expected_code, f'Expected status {expected_code}, got {response.status_code}'


def assert_success_response(response):
    assert response.json().get('success'), 'Expected success=True in response'


def assert_error_message(response, expected_m):
    try:
        result = response.json()
        assert result.get('message') == expected_m, f"Expected message '{expected_m}', got '{result.get('message')}'"
    except JSONDecodeError:
        assert expected_m in response.text, f"Expected message '{expected_m}', got '{response.text}'"
