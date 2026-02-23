from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .indexes_batch_status_post_response_indexes import IndexesBatchStatusPostResponse_indexes

@dataclass
class IndexesBatchStatusPostResponse(Parsable):
    # indexes.Min items: 1 Max items: 1000
    indexes: Optional[list[IndexesBatchStatusPostResponse_indexes]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> IndexesBatchStatusPostResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: IndexesBatchStatusPostResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return IndexesBatchStatusPostResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .indexes_batch_status_post_response_indexes import IndexesBatchStatusPostResponse_indexes

        from .indexes_batch_status_post_response_indexes import IndexesBatchStatusPostResponse_indexes

        fields: dict[str, Callable[[Any], None]] = {
            "indexes": lambda n : setattr(self, 'indexes', n.get_collection_of_object_values(IndexesBatchStatusPostResponse_indexes)),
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
        writer.write_collection_of_object_values("indexes", self.indexes)
    

