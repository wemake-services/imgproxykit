import pytest

try:
    import ninja  # noqa: F401  # pyright: ignore[reportUnusedImport]
except ImportError:  # pragma: no cover
    pytest.skip(reason='django-ninja is not installed', allow_module_level=True)

from http import HTTPStatus

from django.test import Client
from django.urls import reverse
from inline_snapshot import snapshot


def test_image_urls(client: Client) -> None:
    """Return a signed image URL and named variants through Ninja."""
    response = client.get(
        reverse('ninja:images'),
        {'source': 'https://example.com/photo.jpg'},
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == snapshot({
        'url': 'http://localhost:10002/7dV9lZ8AfYhOnPuMrVP2Qn8By9oyDZL7v10syrtyPKA/width:640/format:webp/aHR0cHM6Ly9leGFtcGxlLmNvbS9waG90by5qcGc',
        'variants': {
            'small': 'http://localhost:10002/ByQ8K3zqzIE2gdhBEB-M2v6VdhAxtDqE9n1KB7J7_Vg/width:320/format:webp/aHR0cHM6Ly9leGFtcGxlLmNvbS9waG90by5qcGc',
            'medium': 'http://localhost:10002/7dV9lZ8AfYhOnPuMrVP2Qn8By9oyDZL7v10syrtyPKA/width:640/format:webp/aHR0cHM6Ly9leGFtcGxlLmNvbS9waG90by5qcGc',
            'large': 'http://localhost:10002/bfuStw-Dj6sM3gbgn0Gt5C2oQc50gJVqwtf2lUCZYYI/width:1280/format:webp/aHR0cHM6Ly9leGFtcGxlLmNvbS9waG90by5qcGc',
        },
    })
