import pytest

try:
    import ninja  # noqa: F401  # pyright: ignore[reportUnusedImport]
except ImportError:  # pragma: no cover
    pytest.skip(reason='django-ninja is not installed', allow_module_level=True)

from http import HTTPStatus

from django.db.models.fields.files import FieldFile
from django.test import Client, override_settings
from inline_snapshot import snapshot

from imgproxykit import Transform


def test_image_urls(client: Client) -> None:
    """Return a signed image URL and named variants through Ninja."""
    response = client.get('/ninja/images/', {'source': 's3://images/photo.jpg'})

    assert response.status_code == HTTPStatus.OK
    assert response.json() == snapshot({
        'url': 'http://localhost:10002/'
        'L0RDdxi3h1d9jV7NThc_36IC9chNMxBMoBRJIovd1gM/'
        'width:640/format:webp/czM6Ly9pbWFnZXMvcGhvdG8uanBn',
        'variants': {
            'small': 'http://localhost:10002/'
            'TTVXMU0mo9xIxb_wpkxJLOy-mnWf-INwt8GUmo9BydQ/'
            'width:320/format:webp/czM6Ly9pbWFnZXMvcGhvdG8uanBn',
            'medium': 'http://localhost:10002/'
            'L0RDdxi3h1d9jV7NThc_36IC9chNMxBMoBRJIovd1gM/'
            'width:640/format:webp/czM6Ly9pbWFnZXMvcGhvdG8uanBn',
            'large': 'http://localhost:10002/'
            'K8NJsvWAZYZFY205hJlWifYG6c_ToVZVNjfQW-xAu78/'
            'width:1280/format:webp/czM6Ly9pbWFnZXMvcGhvdG8uanBn',
        },
    })


def test_empty_image_field(client: Client) -> None:
    """Return no URL for a file field without an associated file."""
    response = client.get('/ninja/photos/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'image': None}


def test_image_field(client: Client) -> None:
    """Resolve a file field through its storage URL."""
    response = client.get('/ninja/photos/', {'name': 'photo.jpg'})

    assert response.status_code == HTTPStatus.OK
    assert response.json() == snapshot({
        'image': 'http://localhost:10002/'
        'LOOBG--I3SScE2hY_-vWzU6JhJJXMoZIuytFwtUkCoc/'
        'width:640/format:webp/L3Bob3RvLmpwZw',
    })


def _resolve_s3(source: str | FieldFile) -> str:
    """Build a storage URI from the file name."""
    name = source.name if isinstance(source, FieldFile) else source
    return f's3://images/{name}'


def test_custom_source_resolver(client: Client) -> None:
    """Pass file fields to the configured source resolver."""
    settings = {
        'client': {
            'base_url': 'http://localhost:10002',
            'key': '736563726574',
            'salt': '73616c74',
        },
        'transforms': {'preview': Transform(width=640, format='webp')},
        'source_resolver': _resolve_s3,
    }

    with override_settings(IMGPROXYKIT=settings):
        response = client.get('/ninja/photos/', {'name': 'photo.jpg'})

    assert response.status_code == HTTPStatus.OK
    assert response.json() == snapshot({
        'image': 'http://localhost:10002/'
        'L0RDdxi3h1d9jV7NThc_36IC9chNMxBMoBRJIovd1gM/'
        'width:640/format:webp/czM6Ly9pbWFnZXMvcGhvdG8uanBn',
    })
