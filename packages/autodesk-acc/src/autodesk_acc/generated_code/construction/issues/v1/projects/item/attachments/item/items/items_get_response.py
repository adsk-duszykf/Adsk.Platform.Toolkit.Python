from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .items_get_response_attachments import ItemsGetResponse_attachments

@dataclass
class ItemsGetResponse(Parsable):
    # A collection of attachments linked to the issue.
    attachments: Optional[list[ItemsGetResponse_attachments]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemsGetResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemsGetResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemsGetResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .items_get_response_attachments import ItemsGetResponse_attachments

        from .items_get_response_attachments import ItemsGetResponse_attachments

        fields: dict[str, Callable[[Any], None]] = {
            "attachments": lambda n : setattr(self, 'attachments', n.get_collection_of_object_values(ItemsGetResponse_attachments)),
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
        writer.write_collection_of_object_values("attachments", self.attachments)
    

