from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.signing_key_config import SigningKeyConfig
from ...models.signing_key_details_response import SigningKeyDetailsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SigningKeyConfig | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/signing-keys",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SigningKeyDetailsResponse | None:
    if response.status_code == 201:
        response_201 = SigningKeyDetailsResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SigningKeyDetailsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SigningKeyConfig | Unset = UNSET,
) -> Response[Error | SigningKeyDetailsResponse]:
    """Create a signing key

     Generate an RSA key pair for signing viewer tokens. The private key is returned only in this
    response.

    Args:
        body (SigningKeyConfig | Unset): Signing key configuration

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningKeyDetailsResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: SigningKeyConfig | Unset = UNSET,
) -> Error | SigningKeyDetailsResponse | None:
    """Create a signing key

     Generate an RSA key pair for signing viewer tokens. The private key is returned only in this
    response.

    Args:
        body (SigningKeyConfig | Unset): Signing key configuration

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningKeyDetailsResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SigningKeyConfig | Unset = UNSET,
) -> Response[Error | SigningKeyDetailsResponse]:
    """Create a signing key

     Generate an RSA key pair for signing viewer tokens. The private key is returned only in this
    response.

    Args:
        body (SigningKeyConfig | Unset): Signing key configuration

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningKeyDetailsResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SigningKeyConfig | Unset = UNSET,
) -> Error | SigningKeyDetailsResponse | None:
    """Create a signing key

     Generate an RSA key pair for signing viewer tokens. The private key is returned only in this
    response.

    Args:
        body (SigningKeyConfig | Unset): Signing key configuration

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningKeyDetailsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
