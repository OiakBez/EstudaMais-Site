"""Consulta as versões públicas do EstudaMais no GitHub Releases."""

from __future__ import annotations

import json
import re
import time
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

_CACHE_SECONDS = 300
_cache: dict[str, tuple[float, list[dict[str, Any]]]] = {}
_REPOSITORY_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


class ReleaseFetchError(Exception):
    """Erro controlado ao consultar o GitHub Releases."""


def _format_size(size: int) -> str:
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / (1024 * 1024):.1f} MB"


def get_releases(repository: str) -> list[dict[str, Any]]:
    """Retorna releases que contenham pelo menos um arquivo APK.

    O repositório deve estar no formato proprietário/repositorio e ser público.
    O resultado é armazenado em cache por cinco minutos para evitar chamadas
    desnecessárias à API pública do GitHub.
    """
    repository = (repository or "").strip()
    if not repository:
        raise ReleaseFetchError("O repositório do GitHub ainda não foi configurado.")
    if not _REPOSITORY_PATTERN.fullmatch(repository):
        raise ReleaseFetchError(
            "Configuração inválida. Use o formato usuario/repositorio."
        )

    now = time.monotonic()
    cached = _cache.get(repository)
    if cached and now - cached[0] < _CACHE_SECONDS:
        return cached[1]

    url = f"https://api.github.com/repos/{repository}/releases?per_page=20"
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "EstudaMais-Website/1.0",
        },
    )

    try:
        with urlopen(request, timeout=8) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        if exc.code == 404:
            raise ReleaseFetchError(
                "Repositório não encontrado ou não público. Confira GITHUB_REPOSITORY."
            ) from exc
        if exc.code == 403:
            raise ReleaseFetchError(
                "O limite temporário de consultas do GitHub foi atingido. Tente novamente mais tarde."
            ) from exc
        raise ReleaseFetchError(f"O GitHub respondeu com o erro HTTP {exc.code}.") from exc
    except (URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise ReleaseFetchError(
            "Não foi possível consultar o GitHub agora. Verifique a conexão e tente novamente."
        ) from exc

    releases: list[dict[str, Any]] = []
    for item in payload:
        if item.get("draft"):
            continue

        apk_assets = []
        for asset in item.get("assets", []):
            name = str(asset.get("name", ""))
            download_url = str(asset.get("browser_download_url", ""))
            if name.lower().endswith(".apk") and download_url.startswith("https://github.com/"):
                size = int(asset.get("size") or 0)
                apk_assets.append(
                    {
                        "name": name,
                        "size": size,
                        "size_label": _format_size(size),
                        "download_url": download_url,
                    }
                )

        if not apk_assets:
            continue

        releases.append(
            {
                "tag": item.get("tag_name") or "Versão sem identificação",
                "name": item.get("name") or item.get("tag_name") or "EstudaMais",
                "published_at": item.get("published_at"),
                "url": item.get("html_url", ""),
                "is_prerelease": bool(item.get("prerelease")),
                "notes": item.get("body") or "Sem notas de versão.",
                "assets": apk_assets,
            }
        )

    _cache[repository] = (now, releases)
    return releases
