from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .diffs_batch_status_post_request_body_diffs import DiffsBatchStatusPostRequestBody_diffs

@dataclass
class DiffsBatchStatusPostRequestBody(Parsable):
    # diffs.Min items: 1 Max items: 1000
    diffs: Optional[list[DiffsBatchStatusPostRequestBody_diffs]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DiffsBatchStatusPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DiffsBatchStatusPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DiffsBatchStatusPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .diffs_batch_status_post_request_body_diffs import DiffsBatchStatusPostRequestBody_diffs

        from .diffs_batch_status_post_request_body_diffs import DiffsBatchStatusPostRequestBody_diffs

        fields: dict[str, Callable[[Any], None]] = {
            "diffs": lambda n : setattr(self, 'diffs', n.get_collection_of_object_values(DiffsBatchStatusPostRequestBody_diffs)),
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
    

