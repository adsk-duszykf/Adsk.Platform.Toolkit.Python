from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .relationships_put_request_body_entities import RelationshipsPutRequestBody_entities

@dataclass
class RelationshipsPutRequestBody(Parsable):
    # The entities to be contained in the relationship.Min items: 2 Max items: 2
    entities: Optional[list[RelationshipsPutRequestBody_entities]] = None
    # The UUID that uniquely identifies the relationship. If no ``id`` is supplied, the system automatically allocates one.
    id: Optional[UUID] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RelationshipsPutRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RelationshipsPutRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RelationshipsPutRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .relationships_put_request_body_entities import RelationshipsPutRequestBody_entities

        from .relationships_put_request_body_entities import RelationshipsPutRequestBody_entities

        fields: dict[str, Callable[[Any], None]] = {
            "entities": lambda n : setattr(self, 'entities', n.get_collection_of_object_values(RelationshipsPutRequestBody_entities)),
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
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
        writer.write_collection_of_object_values("entities", self.entities)
        writer.write_uuid_value("id", self.id)
    

