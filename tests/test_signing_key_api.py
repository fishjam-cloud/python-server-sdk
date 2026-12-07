# pylint: disable=missing-function-docstring, missing-module-docstring, redefined-outer-name

import base64

import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from fishjam import FishjamClient, sign_viewer_token
from fishjam.errors import NotFoundError
from tests.support.env import FISHJAM_ID, FISHJAM_MANAGEMENT_TOKEN

NONEXISTENT_SIGNING_KEY_ID = "00000000-0000-0000-0000-000000000000"


@pytest.fixture
def fishjam_client():
    return FishjamClient(FISHJAM_ID, FISHJAM_MANAGEMENT_TOKEN)


def _from_base64url(segment: str) -> bytes:
    return base64.urlsafe_b64decode(segment + "=" * (-len(segment) % 4))


def test_public_key_verifies_tokens_signed_with_the_created_private_key(
    fishjam_client,
):
    signing_key = fishjam_client.create_signing_key(name="python-server-sdk-test")

    try:
        assert signing_key.name == "python-server-sdk-test"
        assert signing_key.fishjam_managed is False
        assert isinstance(signing_key.private_key, str)

        token = sign_viewer_token(signing_key.id, signing_key.private_key, "stream-1")
        header, claims, signature = token.split(".")
        public_key = serialization.load_pem_public_key(
            base64.b64decode(signing_key.public_key)
        )
        assert isinstance(public_key, rsa.RSAPublicKey)

        public_key.verify(
            _from_base64url(signature),
            f"{header}.{claims}".encode(),
            padding.PKCS1v15(),
            hashes.SHA256(),
        )
    finally:
        fishjam_client.delete_signing_key(signing_key.id)


def test_get_and_list_return_the_signing_key_without_its_private_key(
    fishjam_client,
):
    signing_key_id = fishjam_client.create_signing_key().id

    try:
        signing_key = fishjam_client.get_signing_key(signing_key_id)
        all_signing_keys = fishjam_client.get_all_signing_keys()

        assert signing_key.id == signing_key_id
        assert not isinstance(signing_key.private_key, str)
        assert any(key.id == signing_key_id for key in all_signing_keys)
    finally:
        fishjam_client.delete_signing_key(signing_key_id)


def test_get_nonexistent_signing_key_raises_not_found(fishjam_client):
    with pytest.raises(NotFoundError):
        fishjam_client.get_signing_key(NONEXISTENT_SIGNING_KEY_ID)
