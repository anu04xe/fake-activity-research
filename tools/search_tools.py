"""HTTP clients for free scholarly and dataset catalogues."""
from __future__ import annotations
import logging
from typing import Any
import requests
LOGGER = logging.getLogger(__name__)
HEADERS = {"User-Agent": "fake-activity-research/1.0 (academic project)"}
def get_json(url: str, params: dict[str, Any] | None = None, timeout: int = 30) -> dict[str, Any]:
    """Fetch JSON and raise an informative error; callers may safely continue."""
    LOGGER.debug("GET %s params=%s", url, params)
    response = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
    response.raise_for_status()
    return response.json()
def search_openalex(query: str, per_page: int = 10) -> list[dict[str, Any]]:
    data = get_json(
        "https://api.openalex.org/works",
        {"search": query, "per-page": per_page, "select": "id,title,authorships,publication_year,abstract_inverted_index,primary_location,doi,cited_by_count"},
    )
    return data.get("results", [])
def search_datacite(query: str, page_size: int = 10) -> list[dict[str, Any]]:
    data = get_json(
        "https://api.datacite.org/dois",
        {"query": query, "resource-type-id": "dataset", "page[size]": page_size},
    )
    return data.get("data", [])
def search_zenodo(query: str, size: int = 10) -> list[dict[str, Any]]:
    data = get_json("https://zenodo.org/api/records", {"q": query, "size": size})
    return data.get("hits", {}).get("hits", [])