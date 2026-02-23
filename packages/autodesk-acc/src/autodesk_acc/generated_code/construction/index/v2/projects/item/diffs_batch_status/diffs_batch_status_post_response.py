from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .diffs_batch_status_post_response_diffs import DiffsBatchStatusPostResponse_diffs

@dataclass
class DiffsBatchStatusPostResponse(Parsable):
    # diffs.
    diffs: Optional[list[DiffsBatchStatusPostResponse_diffs]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DiffsBatchStatusPostResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DiffsBatchStatusPostResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DiffsBatchStatusPostResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .diffs_batch_status_post_response_diffs import DiffsBatchStatusPostResponse_diffs

        from .diffs_batch_status_post_response_diffs import DiffsBatchStatusPostResponse_diffs

        fields: dict[str, Callable[[Any], None]] = {
            "diffs": lambda n : setattr(self, 'diffs', n.get_collection_of_object_values(DiffsBatchStatusPostResponse_diffs)),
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
        writer.write_collection_of_object_values("diffs", self.diffs)
    

