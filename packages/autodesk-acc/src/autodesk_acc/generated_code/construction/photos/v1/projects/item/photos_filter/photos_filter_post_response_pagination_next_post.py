from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .photos_filter_post_response_pagination_next_post_body import PhotosFilterPostResponse_pagination_nextPost_body

@dataclass
class PhotosFilterPostResponse_pagination_nextPost(Parsable):
    # The body property
    body: Optional[PhotosFilterPostResponse_pagination_nextPost_body] = None
    # The url property
    url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PhotosFilterPostResponse_pagination_nextPost:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PhotosFilterPostResponse_pagination_nextPost
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PhotosFilterPostResponse_pagination_nextPost()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .photos_filter_post_response_pagination_next_post_body import PhotosFilterPostResponse_pagination_nextPost_body

        from .photos_filter_post_response_pagination_next_post_body import PhotosFilterPostResponse_pagination_nextPost_body

        fields: dict[str, Callable[[Any], None]] = {
            "body": lambda n : setattr(self, 'body', n.get_object_value(PhotosFilterPostResponse_pagination_nextPost_body)),
            "url": lambda n : setattr(self, 'url', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value("body", self.body)
        writer.write_str_value("url", self.url)
    

