from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .relationships_intersect_post_response_page import RelationshipsIntersectPostResponse_page
    from .relationships_intersect_post_response_relationships import RelationshipsIntersectPostResponse_relationships

@dataclass
class RelationshipsIntersectPostResponse(Parsable):
    # Paging information associated with a paging response.
    page: Optional[RelationshipsIntersectPostResponse_page] = None
    # The list of relationships.Max items: 100
    relationships: Optional[list[RelationshipsIntersectPostResponse_relationships]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RelationshipsIntersectPostResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RelationshipsIntersectPostResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RelationshipsIntersectPostResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .relationships_intersect_post_response_page import RelationshipsIntersectPostResponse_page
        from .relationships_intersect_post_response_relationships import RelationshipsIntersectPostResponse_relationships

        from .relationships_intersect_post_response_page import RelationshipsIntersectPostResponse_page
        from .relationships_intersect_post_response_relationships import RelationshipsIntersectPostResponse_relationships

        fields: dict[str, Callable[[Any], None]] = {
            "page": lambda n : setattr(self, 'page', n.get_object_value(RelationshipsIntersectPostResponse_page)),
            "relationships": lambda n : setattr(self, 'relationships', n.get_collection_of_object_values(RelationshipsIntersectPostResponse_relationships)),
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
        writer.write_object_value("page", self.page)
        writer.write_collection_of_object_values("relationships", self.relationships)
    

