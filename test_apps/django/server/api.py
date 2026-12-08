from typing import cast

from django.db.models import FileField, Model
from django.db.models.fields.files import FieldFile
from django.http import HttpRequest
from ninja import NinjaAPI, Schema

from imgproxykit.integrations.django import imgproxy_url, imgproxy_variants

api = NinjaAPI(docs_url=None)


class ImageOut(Schema):
    """Return a preview URL and responsive variants for one source."""

    url: str
    variants: dict[str, str]

    @staticmethod
    def resolve_url(payload: dict[str, str]) -> str:  # noqa: WPS602
        """Build the preview URL from the source."""
        return imgproxy_url(payload['image'], 'preview')

    @staticmethod
    def resolve_variants(payload: dict[str, str]) -> dict[str, str]:  # noqa: WPS602
        """Build responsive variants from the source."""
        return imgproxy_variants(payload['image'], 'responsive')


class Photo:
    """Hold an optional file field without a database."""

    def __init__(self, name: str) -> None:
        """Wrap a stored file name in a file field."""
        self.image = FieldFile(cast('Model', None), FileField(), name)


class PhotoOut(Schema):
    """Return a preview URL that is empty without an image."""

    image: str | None

    @staticmethod
    def resolve_image(photo: Photo) -> str | None:  # noqa: WPS602
        """Skip the shortcut when there is no associated file."""
        return imgproxy_url(photo.image, 'preview') if photo.image else None


@api.get('/images/', response=ImageOut)
def images(request: HttpRequest, source: str) -> dict[str, str]:
    """Return an image URL and named image variants."""
    return {'image': source}


@api.get('/photos/', response=PhotoOut)
def photos(request: HttpRequest, name: str = '') -> Photo:
    """Return a preview URL for a stored file name."""
    return Photo(name)
