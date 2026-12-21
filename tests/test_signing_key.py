# pylint: disable=missing-function-docstring, missing-module-docstring

import datetime
import uuid

from fishjam import SigningKey
from fishjam._fishjam_openapi_client.models import SigningKeyAlgorithm


def test_printing_a_signing_key_hides_its_private_key():
    signing_key = SigningKey(
        algorithm=SigningKeyAlgorithm.RS256,
        created_at=datetime.datetime.now(datetime.timezone.utc),
        fishjam_managed=False,
        id=uuid.uuid4(),
        name="my-backend",
        public_key="public-pem",
        tenant_id="tenant-1",
        private_key="private-pem",
    )

    assert "private-pem" not in repr(signing_key)
    assert "private-pem" not in str(signing_key)
    assert signing_key.private_key == "private-pem"
