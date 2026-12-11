from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.signing_key_algorithm import SigningKeyAlgorithm
from ..types import UNSET, Unset

T = TypeVar("T", bound="SigningKey")


@_attrs_define
class SigningKey:
    """RSA key pair that signs viewer tokens of the tenant's private streams

    Attributes:
        algorithm (SigningKeyAlgorithm): Signing algorithm
        created_at (datetime.datetime):
        fishjam_managed (bool): Whether Fishjam keeps the private key to issue viewer tokens through the viewer API
        id (UUID): Signing key ID, sent as `kid` in the header of viewer tokens
        name (None | str): Name of the signing key
        public_key (str): Base64-encoded PEM public key
        tenant_id (str): ID of the tenant owning the signing key
        private_key (str | Unset): Base64-encoded PEM private key. Returned only when the signing key is created;
            Fishjam doesn't store it
    """

    algorithm: SigningKeyAlgorithm
    created_at: datetime.datetime
    fishjam_managed: bool
    id: UUID
    name: None | str
    public_key: str
    tenant_id: str
    private_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm.value

        created_at = self.created_at.isoformat()

        fishjam_managed = self.fishjam_managed

        id = str(self.id)

        name: None | str
        name = self.name

        public_key = self.public_key

        tenant_id = self.tenant_id

        private_key = self.private_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "algorithm": algorithm,
            "createdAt": created_at,
            "fishjamManaged": fishjam_managed,
            "id": id,
            "name": name,
            "publicKey": public_key,
            "tenantId": tenant_id,
        })
        if private_key is not UNSET:
            field_dict["privateKey"] = private_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        algorithm = SigningKeyAlgorithm(d.pop("algorithm"))

        created_at = isoparse(d.pop("createdAt"))

        fishjam_managed = d.pop("fishjamManaged")

        id = UUID(d.pop("id"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        public_key = d.pop("publicKey")

        tenant_id = d.pop("tenantId")

        private_key = d.pop("privateKey", UNSET)

        signing_key = cls(
            algorithm=algorithm,
            created_at=created_at,
            fishjam_managed=fishjam_managed,
            id=id,
            name=name,
            public_key=public_key,
            tenant_id=tenant_id,
            private_key=private_key,
        )

        signing_key.additional_properties = d
        return signing_key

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
