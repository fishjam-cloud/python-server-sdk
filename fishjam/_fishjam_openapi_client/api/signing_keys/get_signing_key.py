from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.signing_key_details_response import SigningKeyDetailsResponse
from ...types import Response


def _get_kwargs(
    signing_key_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/signing-keys/{signing_key_id}".format(
            signing_key_id=quote(str(signing_key_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SigningKeyDetailsResponse | None:
    if response.status_code == 200:
        response_200 = SigningKeyDetailsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    signing_key_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | SigningKeyDetailsResponse]:
    """Get a signing key

     Get a signing key with its public key.

    Args:
        signing_key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningKeyDetailsResponse]
    """

    kwargs = _get_kwargs(
        signing_key_id=signing_key_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    signing_key_id: str,
    *,
    client: AuthenticatedClient,
) -> Error | SigningKeyDetailsResponse | None:
    """Get a signing key

     Get a signing key with its public key.

    Args:
        signing_key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningKeyDetailsResponse
    """

    return sync_detailed(
        signing_key_id=signing_key_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    signing_key_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | SigningKeyDetailsResponse]:
    """Get a signing key

     Get a signing key with its public key.

    Args:
        signing_key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SigningKeyDetailsResponse]
    """

    kwargs = _get_kwargs(
        signing_key_id=signing_key_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    signing_key_id: str,
    *,
    client: AuthenticatedClient,
) -> Error | SigningKeyDetailsResponse | None:
    """Get a signing key

     Get a signing key with its public key.

    Args:
        signing_key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SigningKeyDetailsResponse
    """

    return (
        await asyncio_detailed(
            signing_key_id=signing_key_id,
            client=client,
        )
    ).parsed
