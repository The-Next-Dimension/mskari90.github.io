from typing import Annotated

from fastapi import Depends, Header, HTTPException


async def get_api_key(x_api_key: Annotated[str | None, Header(..., alias="x-api-key")]) -> str:
    if not x_api_key:
        raise HTTPException(status_code=401, detail="Missing API key.")
    return x_api_key


async def require_auth(api_key: Annotated[str, Depends(get_api_key)]) -> str:
    return api_key
