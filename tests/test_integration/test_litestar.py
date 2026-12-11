# Optional integration tests require their framework.
import pytest

try:
    import litestar  # noqa: F401  # pyright: ignore[reportUnusedImport]
except ImportError:  # pragma: no cover
    pytest.skip(reason='litestar is not installed', allow_module_level=True)

from http import HTTPStatus

import zapros
from inline_snapshot import snapshot


@pytest.mark.asyncio
async def test_image_url(litestar_client: zapros.AsyncClient) -> None:
    """Ensure that the image endpoint returns a signed imgproxy URL."""
    response = await litestar_client.get(
        '/images',
        params={'source': 'https://example.com/photo.jpg'},
    )

    assert response.status == HTTPStatus.OK
    assert response.json == snapshot({
        'url': 'http://localhost:10002/IHhS1cd4Wr2Z0ONyweQdAiGwJcX-QXOjlAveLw-ZXZc/format:webp/width:640/aHR0cHM6Ly9leGFtcGxlLmNvbS9waG90by5qcGc'
    })


@pytest.mark.asyncio
async def test_image_variants(litestar_client: zapros.AsyncClient) -> None:
    """Ensure that the variants endpoint serializes nested dataclass fields."""
    response = await litestar_client.get(
        '/images/variants',
        params={'source': 'https://example.com/photo.jpg'},
    )

    assert response.status == HTTPStatus.OK
    assert response.json == snapshot({
        'images': {
            'thumbnail': 'http://localhost:10002/1SDUXnn1BVHu6Ixcmy_GJWKI2_Lfizy_ycJYFQayaWA/format:webp/width:320/aHR0cHM6Ly9leGFtcGxlLmNvbS9waG90by5qcGc',
            'preview': 'http://localhost:10002/IHhS1cd4Wr2Z0ONyweQdAiGwJcX-QXOjlAveLw-ZXZc/format:webp/width:640/aHR0cHM6Ly9leGFtcGxlLmNvbS9waG90by5qcGc',
        }
    })
