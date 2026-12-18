# pylint: disable=missing-function-docstring, missing-module-docstring, redefined-outer-name

import base64
import json
import time
import uuid

import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from fishjam import sign_viewer_token

SIGNING_KEY_ID = "f1d5c7a2-8e1b-4a8f-9a7c-2b3d4e5f6a7b"
ROOM_ID = "stream-1"


@pytest.fixture(scope="module")
def rsa_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


@pytest.fixture(scope="module")
def private_key(rsa_key):
    pem = rsa_key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    return base64.b64encode(pem).decode()


def _from_base64url(segment: str) -> bytes:
    return base64.urlsafe_b64decode(segment + "=" * (-len(segment) % 4))


def _decode(token: str) -> tuple[dict, dict]:
    header, claims, _signature = token.split(".")
    return json.loads(_from_base64url(header)), json.loads(_from_base64url(claims))


def test_header_names_the_signing_key(private_key):
    header, _claims = _decode(sign_viewer_token(SIGNING_KEY_ID, private_key, ROOM_ID))

    assert header == {
        "alg": "RS256",
        "typ": "fishjam-viewer+jwt",
        "kid": SIGNING_KEY_ID,
    }


def test_segments_are_unpadded_base64url(private_key):
    token = sign_viewer_token(SIGNING_KEY_ID, private_key, ROOM_ID)

    assert "=" not in token


def test_public_key_verifies_the_signature(rsa_key, private_key):
    header, claims, signature = sign_viewer_token(
        SIGNING_KEY_ID, private_key, ROOM_ID
    ).split(".")

    rsa_key.public_key().verify(
        _from_base64url(signature),
        f"{header}.{claims}".encode(),
        padding.PKCS1v15(),
        hashes.SHA256(),
    )


def test_defaults_to_a_random_viewer_id_and_a_24_hour_lifetime(private_key):
    _header, claims = _decode(sign_viewer_token(SIGNING_KEY_ID, private_key, ROOM_ID))
    _header, other_claims = _decode(
        sign_viewer_token(SIGNING_KEY_ID, private_key, ROOM_ID)
    )

    assert claims["aud"] == "fishjam:viewer"
    assert claims["sub"] == ROOM_ID
    assert uuid.UUID(claims["jti"])
    assert claims["exp"] - claims["iat"] == 24 * 60 * 60
    assert abs(claims["iat"] - time.time()) < 5
    assert other_claims["jti"] != claims["jti"]


def test_uses_the_given_viewer_id_and_lifetime(private_key):
    _header, claims = _decode(
        sign_viewer_token(
            SIGNING_KEY_ID, private_key, ROOM_ID, viewer_id="viewer-1", expires_in=60
        )
    )

    assert claims["jti"] == "viewer-1"
    assert claims["exp"] - claims["iat"] == 60


def test_accepts_a_uuid_signing_key_id(private_key):
    header, _claims = _decode(
        sign_viewer_token(uuid.UUID(SIGNING_KEY_ID), private_key, ROOM_ID)
    )

    assert header["kid"] == SIGNING_KEY_ID


@pytest.mark.parametrize("viewer_id", ["", "a" * 129, "é" * 65])
def test_rejects_a_viewer_id_outside_1_to_128_bytes(private_key, viewer_id):
    with pytest.raises(ValueError):
        sign_viewer_token(SIGNING_KEY_ID, private_key, ROOM_ID, viewer_id=viewer_id)


def test_accepts_a_128_byte_viewer_id(private_key):
    _header, claims = _decode(
        sign_viewer_token(SIGNING_KEY_ID, private_key, ROOM_ID, viewer_id="a" * 128)
    )

    assert claims["jti"] == "a" * 128


@pytest.mark.parametrize("expires_in", [0, -60, 1.5])
def test_rejects_a_lifetime_that_is_not_a_positive_whole_number(
    private_key, expires_in
):
    with pytest.raises(ValueError):
        sign_viewer_token(SIGNING_KEY_ID, private_key, ROOM_ID, expires_in=expires_in)
