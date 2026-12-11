from dataclasses import dataclass
from typing import Annotated, Final

from django.http import HttpRequest
from ninja import NinjaAPI, Schema

from imgproxykit import Transform
from imgproxykit.integrations.django import imgproxy_variants

_SOURCE_URL: Final = 'https://originals.example.com/photo.jpg'

api = NinjaAPI()


@dataclass(frozen=True, slots=True)
class ProductImages:
    """Named image variants exposed by the API."""

    small: Annotated[str, Transform(width=320)]  # (1)!
    large: Annotated[str, Transform(width=1280)]


class ImageResponse(Schema):
    """Named image variants."""

    images: ProductImages  # (2)!


@api.get('/images', response=ImageResponse)
def images(request: HttpRequest) -> ImageResponse:
    """Return the configured image variants."""
    urls = imgproxy_variants(_SOURCE_URL, ProductImages)  # (3)!
    return ImageResponse(images=urls)
