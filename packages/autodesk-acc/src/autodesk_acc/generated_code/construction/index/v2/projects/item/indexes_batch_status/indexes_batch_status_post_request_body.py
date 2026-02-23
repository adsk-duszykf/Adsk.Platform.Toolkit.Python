from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .indexes_batch_status_post_request_body_versions import IndexesBatchStatusPostRequestBody_versions

@dataclass
class IndexesBatchStatusPostRequestBody(Parsable):
    # versions.Min items: 1 Max items: 1000
    versions: Optional[list[IndexesBatchStatusPostRequestBody_versions]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> IndexesBatchStatusPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: IndexesBatchStatusPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return IndexesBatchStatusPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .indexes_batch_status_post_request_body_versions import IndexesBatchStatusPostRequestBody_versions

        from .indexes_batch_status_post_request_body_versions import IndexesBatchStatusPostRequestBody_versions

        fields: dict[str, Callable[[Any], None]] = {
            "versions": lambda n : setattr(self, 'versions', n.get_collection_of_object_values(IndexesBatchStatusPostRequestBody_versions)),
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
        writer.write_collection_of_object_values("versions", self.versions)
    

