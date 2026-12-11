from django.http import HttpRequest
from ninja import NinjaAPI

from imgproxykit.integrations.django import imgproxy_url, imgproxy_variants

ninja_api = NinjaAPI(docs_url=None, urls_namespace='ninja')


@ninja_api.get('/images/')
def images(
    request: HttpRequest,
    source: str,
) -> dict[str, str | dict[str, str]]:
    """Return an image URL and named image variants."""
    return {
        'url': imgproxy_url(source, 'preview'),
        'variants': imgproxy_variants(source, 'responsive'),
    }
