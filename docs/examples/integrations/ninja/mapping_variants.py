from typing import Final

from django.http import HttpRequest
from ninja import NinjaAPI, Schema

from imgproxykit import Transform
from imgproxykit.integrations.django import imgproxy_variants

_SOURCE_URL: Final = 'https://originals.example.com/photo.jpg'

api = NinjaAPI()


class ProductImages(Schema):
    """Named image variants exposed by the API."""

    small: str
    large: str


class ImageResponse(Schema):
    """Named image variants."""

    images: ProductImages  # (1)!


@api.get('/images', response=ImageResponse)
def images(request: HttpRequest) -> ImageResponse:
    """Return the configured image variants."""
    urls = imgproxy_variants(
        _SOURCE_URL,
        {  # (2)!
            'small': Transform(width=320),
            'large': Transform(width=1280),
        },
    )
    return ImageResponse(images=ProductImages(**urls))  # (3)!
