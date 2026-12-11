from typing import Any, final

from rest_framework import serializers

from imgproxykit.integrations.drf import ImgproxyURLField, ImgproxyVariantsField


@final
class ImageSerializer(serializers.Serializer[Any]):
    """Return a preview URL and responsive variants."""

    url = ImgproxyURLField(source='image', transform='preview')
    variants = ImgproxyVariantsField(source='image', variants='responsive')
