"""Module for signing livestream viewer tokens with a signing key."""

import base64
import json
import time
import uuid
from uuid import UUID

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

_DAY_IN_SECONDS = 24 * 60 * 60
_MAX_VIEWER_ID_BYTES = 128


def _to_base64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _encode(segment: dict) -> str:
    return _to_base64url(json.dumps(segment, separators=(",", ":")).encode())


def sign_viewer_token(
    signing_key_id: str | UUID,
    private_key: str,
    room_id: str,
    *,
    viewer_id: str | None = None,
    expires_in: int = _DAY_IN_SECONDS,
) -> str:
    """Sign a livestream viewer token locally, without a request to Fishjam.

    The token lets one viewer watch a private livestream of the signing key's
    owner. It can't be revoked: it stays valid until it expires, even if the
    viewer is deleted.

    Args:
        signing_key_id: The ID of a signing key created with
            `FishjamClient.create_signing_key`.
        private_key: The base64-encoded PEM private key returned by
            `FishjamClient.create_signing_key`.
        room_id: The ID of the livestream room the viewer may watch.
        viewer_id: The ID of the viewer, from 1 to 128 bytes. A viewer
            connecting with an ID that already watches the livestream replaces
            the previous connection. Defaults to a random UUID.
        expires_in: The lifetime of the token in seconds. Defaults to 24 hours.

    Returns:
        str: The signed viewer token.

    Raises:
        ValueError: If the viewer ID isn't from 1 to 128 bytes long, the
            lifetime isn't a positive whole number of seconds, or the private
            key isn't an RSA private key.
    """
    if viewer_id is None:
        viewer_id = str(uuid.uuid4())
    elif not 1 <= len(viewer_id.encode()) <= _MAX_VIEWER_ID_BYTES:
        raise ValueError("The viewer ID must be from 1 to 128 bytes long")
    if not isinstance(expires_in, int) or expires_in <= 0:
        raise ValueError(
            "The token lifetime must be a positive whole number of seconds"
        )

    issued_at = int(time.time())
    header = _encode({
        "alg": "RS256",
        "typ": "fishjam-viewer+jwt",
        "kid": str(signing_key_id),
    })
    claims = _encode({
        "aud": "fishjam:viewer",
        "sub": room_id,
        "jti": viewer_id,
        "iat": issued_at,
        "exp": issued_at + expires_in,
    })
    key = serialization.load_pem_private_key(
        base64.b64decode(private_key), password=None
    )
    if not isinstance(key, rsa.RSAPrivateKey):
        raise ValueError("The signing key must be an RSA private key")

    signature = key.sign(
        f"{header}.{claims}".encode(), padding.PKCS1v15(), hashes.SHA256()
    )
    return f"{header}.{claims}.{_to_base64url(signature)}"
