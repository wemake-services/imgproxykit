from typing import Final

from django.http import HttpRequest
from ninja import NinjaAPI, Schema

from imgproxykit.integrations.django import imgproxy_url

_SOURCE_URL: Final = 'https://originals.example.com/photo.jpg'

api = NinjaAPI()


class ImageResponse(Schema):
    """Generated image URL."""

    image: str


@api.get('/image', response=ImageResponse)
def image(request: HttpRequest) -> ImageResponse:
    """Return a transformed image URL."""
    url = imgproxy_url(_SOURCE_URL, 'thumbnail')  # (1)!
    return ImageResponse(image=url)
