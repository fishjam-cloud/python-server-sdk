# pylint: disable=missing-class-docstring, missing-function-docstring, missing-module-docstring

from unittest.mock import patch

import pytest

from fishjam import FishjamClient
from fishjam._fishjam_openapi_client.models import PeerDetailsResponse

PEER = {
    "id": "p1",
    "metadata": {},
    "status": "disconnected",
    "subscribeMode": "auto",
    "subscriptions": {"peers": [], "tracks": []},
    "tracks": [],
    "type": "webrtc",
}


def _create_peer(peer_websocket_url=None):
    data = {"peer": PEER, "token": "t1"}
    if peer_websocket_url is not None:
        data["peer_websocket_url"] = peer_websocket_url
    response = PeerDetailsResponse.from_dict({"data": data})

    client = FishjamClient(fishjam_id="fjm_test", management_token="tok_test")
    with patch.object(FishjamClient, "_request", return_value=response):
        return client.create_peer("room-1")


class TestCreatePeer:
    def test_still_unpacks_to_peer_and_token(self):
        peer, token = _create_peer("wss://media-node/socket/peer/websocket")

        assert peer.id == "p1"
        assert token == "t1"

    def test_exposes_peer_and_token_as_attributes(self):
        result = _create_peer("wss://media-node/socket/peer/websocket")

        assert result.peer.id == "p1"
        assert result.token == "t1"

    @pytest.mark.parametrize(
        ("returned", "expected"),
        [
            (
                "wss://media-node/socket/peer/websocket",
                "wss://media-node/socket/peer/websocket",
            ),
            (
                "http://localhost:5000/socket/peer/websocket",
                "ws://localhost:5000/socket/peer/websocket",
            ),
            (
                "wss://http-node/socket/peer/websocket",
                "wss://http-node/socket/peer/websocket",
            ),
            (
                "media-node.fishjam.io/socket/peer/websocket",
                "wss://media-node.fishjam.io/socket/peer/websocket",
            ),
        ],
    )
    def test_returns_normalized_peer_websocket_url(self, returned, expected):
        assert _create_peer(returned).peer_websocket_url == expected

    @pytest.mark.parametrize("returned", [None, ""])
    def test_peer_websocket_url_is_none_when_server_returns_none(self, returned):
        assert _create_peer(returned).peer_websocket_url is None
