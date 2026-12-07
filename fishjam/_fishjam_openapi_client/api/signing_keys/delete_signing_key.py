from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    signing_key_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/signing-keys/{signing_key_id}".format(
            signing_key_id=quote(str(signing_key_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Error]:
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
) -> Response[Any | Error]:
    """Delete a signing key

     Delete a signing key. Viewers can no longer connect with tokens signed by it, while connected
    viewers keep watching. Deleting the Fishjam managed key stops viewer token issuance through the
    viewer API for private streams.

    Args:
        signing_key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
) -> Any | Error | None:
    """Delete a signing key

     Delete a signing key. Viewers can no longer connect with tokens signed by it, while connected
    viewers keep watching. Deleting the Fishjam managed key stops viewer token issuance through the
    viewer API for private streams.

    Args:
        signing_key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        signing_key_id=signing_key_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    signing_key_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error]:
    """Delete a signing key

     Delete a signing key. Viewers can no longer connect with tokens signed by it, while connected
    viewers keep watching. Deleting the Fishjam managed key stops viewer token issuance through the
    viewer API for private streams.

    Args:
        signing_key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
) -> Any | Error | None:
    """Delete a signing key

     Delete a signing key. Viewers can no longer connect with tokens signed by it, while connected
    viewers keep watching. Deleting the Fishjam managed key stops viewer token issuance through the
    viewer API for private streams.

    Args:
        signing_key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            signing_key_id=signing_key_id,
            client=client,
        )
    ).parsed
