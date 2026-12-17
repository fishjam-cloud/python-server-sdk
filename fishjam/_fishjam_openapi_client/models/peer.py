from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.peer_status import PeerStatus
from ..models.peer_type import PeerType
from ..models.subscribe_mode import SubscribeMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.peer_metadata import PeerMetadata
    from ..models.subscriptions import Subscriptions
    from ..models.track import Track


T = TypeVar("T", bound="Peer")


@_attrs_define
class Peer:
    """Describes peer status

    Attributes:
        id (str): Assigned peer id Example: 4a1c1164-5fb7-425d-89d7-24cdb8fff1cf.
        metadata (None | PeerMetadata): Custom metadata set by the peer Example: {'name': 'FishjamUser'}.
        status (PeerStatus): Informs about the peer status Example: disconnected.
        subscribe_mode (SubscribeMode): Configuration of peer's subscribing policy
        subscriptions (Subscriptions): Describes peer's subscriptions in manual mode
        tracks (list[Track]): List of all peer's tracks
        type_ (PeerType): Peer type Example: webrtc.
        connect_url (str | Unset): Full URL the peer connects to. Clients open it exactly as received, without changing
            its path, query or scheme; the scheme names the transport. Absent for peers that don't connect themselves, such
            as VAPI peers. Example: wss://fishjam.example.com/api/v1/ws/abc123/socket/peer/websocket.
    """

    id: str
    metadata: None | PeerMetadata
    status: PeerStatus
    subscribe_mode: SubscribeMode
    subscriptions: Subscriptions
    tracks: list[Track]
    type_: PeerType
    connect_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.peer_metadata import PeerMetadata

        id = self.id

        metadata: dict[str, Any] | None
        if isinstance(self.metadata, PeerMetadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        status = self.status.value

        subscribe_mode = self.subscribe_mode.value

        subscriptions = self.subscriptions.to_dict()

        tracks = []
        for tracks_item_data in self.tracks:
            tracks_item = tracks_item_data.to_dict()
            tracks.append(tracks_item)

        type_ = self.type_.value

        connect_url = self.connect_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "metadata": metadata,
            "status": status,
            "subscribeMode": subscribe_mode,
            "subscriptions": subscriptions,
            "tracks": tracks,
            "type": type_,
        })
        if connect_url is not UNSET:
            field_dict["connectUrl"] = connect_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.peer_metadata import PeerMetadata
        from ..models.subscriptions import Subscriptions
        from ..models.track import Track

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_metadata(data: object) -> None | PeerMetadata:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_peer_metadata_type_0 = PeerMetadata.from_dict(data)

                return componentsschemas_peer_metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PeerMetadata, data)

        metadata = _parse_metadata(d.pop("metadata"))

        status = PeerStatus(d.pop("status"))

        subscribe_mode = SubscribeMode(d.pop("subscribeMode"))

        subscriptions = Subscriptions.from_dict(d.pop("subscriptions"))

        tracks = []
        _tracks = d.pop("tracks")
        for tracks_item_data in _tracks:
            tracks_item = Track.from_dict(tracks_item_data)

            tracks.append(tracks_item)

        type_ = PeerType(d.pop("type"))

        connect_url = d.pop("connectUrl", UNSET)

        peer = cls(
            id=id,
            metadata=metadata,
            status=status,
            subscribe_mode=subscribe_mode,
            subscriptions=subscriptions,
            tracks=tracks,
            type_=type_,
            connect_url=connect_url,
        )

        peer.additional_properties = d
        return peer

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
