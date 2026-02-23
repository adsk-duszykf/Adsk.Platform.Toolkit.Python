from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class VersionSetsBatchGetPostResponse_results_collection(Parsable):
    """
    The collection object, if assigned. If no collection is assigned, this value is ``null``.
    """
    # The unique identifier of the collection.
    id: Optional[UUID] = None
    # The name of the collection. This corresponds to the Name column in the ACC Sheets Collections Settings UI.Max length: 255
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VersionSetsBatchGetPostResponse_results_collection:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VersionSetsBatchGetPostResponse_results_collection
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VersionSetsBatchGetPostResponse_results_collection()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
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
        writer.write_uuid_value("id", self.id)
        writer.write_str_value("name", self.name)
    

