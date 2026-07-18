import pytest
import base64


def test_login_valid_credentials(session, base_url):
    # POST to the auth endpoint with known valid credentials
    response = session.post(
        f"{base_url}/auth/login",
        json={"username": "mor_2314", "password": "83r5^_"},
    )
    assert response.status_code == 201

    # Verify a token string is returned in the response
    data = response.json()
    assert "token" in data
    assert isinstance(data["token"], str)
    assert len(data["token"]) > 0


def test_token_is_valid_jwt_format(session, base_url):
    # Log in to get a fresh token
    response = session.post(
        f"{base_url}/auth/login",
        json={"username": "mor_2314", "password": "83r5^_"},
    )
    assert response.status_code == 201

    # Split the token into its three JWT segments
    token = response.json()["token"]
    parts = token.split(".")
    assert len(parts) == 3, "JWT should have 3 dot-separated segments"

    # Verify the header and payload are valid base64
    for part in parts[:2]:
        padded = part + "=" * (4 - len(part) % 4)
        decoded = base64.urlsafe_b64decode(padded)
        assert len(decoded) > 0


def test_login_invalid_credentials(session, base_url):
    # Attempt login with credentials that don't exist
    response = session.post(
        f"{base_url}/auth/login",
        json={"username": "invalid_user", "password": "wrong_password"},
    )
    # Either a non-200 status or no token in the response
    assert response.status_code != 201 or "token" not in response.json()






