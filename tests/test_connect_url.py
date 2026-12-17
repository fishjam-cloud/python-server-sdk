# pylint: disable=missing-class-docstring, missing-function-docstring, missing-module-docstring

from contextlib import contextmanager
from unittest.mock import patch

import httpx
import pytest

from fishjam import FishjamClient

FISHJAM_ID = "fjm_test"
ROOM_ID = "room-1"


def _peer(type_: str, connect_url: str | None) -> dict:
    peer = {
        "id": "peer-1",
        "metadata": {},
        "status": "disconnected",
        "subscribeMode": "auto",
        "subscriptions": {"peers": [], "tracks": []},
        "tracks": [],
        "type": type_,
    }
    if connect_url is not None:
        peer["connectUrl"] = connect_url
    return peer


@contextmanager
def add_peer_returns(
    type_: str,
    connect_url: str | None = None,
    peer_websocket_url: str | None = None,
):
    data = {"peer": _peer(type_, connect_url), "token": "peer-token"}
    if peer_websocket_url is not None:
        data["peer_websocket_url"] = peer_websocket_url

    def handle_request(request: httpx.Request, **_kwargs):
        return httpx.Response(201, json={"data": data}, request=request)

    with patch.object(
        httpx.HTTPTransport, "handle_request", side_effect=handle_request
    ):
        yield


class TestCreatePeer:
    def test_unpacks_to_peer_and_token(self):
        with add_peer_returns("webrtc"):
            peer, token = FishjamClient(FISHJAM_ID, "token").create_peer(ROOM_ID)

        assert peer.id == "peer-1"
        assert token == "peer-token"

    def test_peer_carries_the_connect_url(self):
        url = "wss://fishjam.example.com/api/v1/ws/abc123/socket/peer/websocket"

        with add_peer_returns("webrtc", connect_url=url):
            peer, _token = FishjamClient(FISHJAM_ID, "token").create_peer(ROOM_ID)

        assert peer.connect_url == url


class TestCreateAgent:
    @pytest.mark.parametrize(
        "connect_url",
        [
            "wss://fishjam.example.com/api/v1/ws/abc123/socket/agent/websocket",
            "ws://localhost:5002/api/v1/ws/abc123/socket/agent/websocket",
            "wss://http-node.example.com/agent?v=2",
        ],
    )
    def test_connects_to_the_connect_url_as_is(self, connect_url):
        with add_peer_returns(
            "agent",
            connect_url=connect_url,
            peer_websocket_url="other.example.com/socket/peer/websocket",
        ):
            agent = FishjamClient(FISHJAM_ID, "token").create_agent(ROOM_ID)

        assert agent._socket_url == connect_url

    @pytest.mark.parametrize("connect_url", [None, ""])
    def test_falls_back_to_the_peer_websocket_url(self, connect_url):
        with add_peer_returns(
            "agent",
            connect_url=connect_url,
            peer_websocket_url="fishjam.example.com/api/v1/ws/abc123/socket/peer/websocket",
        ):
            agent = FishjamClient(FISHJAM_ID, "token").create_agent(ROOM_ID)

        assert (
            agent._socket_url
            == "wss://fishjam.example.com/api/v1/ws/abc123/socket/agent/websocket"
        )

    def test_falls_back_to_the_fishjam_url(self):
        with add_peer_returns("agent"):
            agent = FishjamClient(FISHJAM_ID, "token").create_agent(ROOM_ID)

        assert (
            agent._socket_url
            == "wss://fishjam.io/api/v1/connect/fjm_test/socket/agent/websocket"
        )
