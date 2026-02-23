from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .status_step_sets_post_request_body_values import StatusStepSetsPostRequestBody_values

@dataclass
class StatusStepSetsPostRequestBody(Parsable):
    # A description of the status set.Max length: 500
    description: Optional[str] = None
    # The display name for the status set. This name appears in the Assets UI when viewing status sets.Max length: 100
    name: Optional[str] = None
    # An array of asset statuses to populate the new status set. This array defines new statuses.
    values: Optional[list[StatusStepSetsPostRequestBody_values]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> StatusStepSetsPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: StatusStepSetsPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return StatusStepSetsPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .status_step_sets_post_request_body_values import StatusStepSetsPostRequestBody_values

        from .status_step_sets_post_request_body_values import StatusStepSetsPostRequestBody_values

        fields: dict[str, Callable[[Any], None]] = {
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "values": lambda n : setattr(self, 'values', n.get_collection_of_object_values(StatusStepSetsPostRequestBody_values)),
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
        writer.write_str_value("description", self.description)
        writer.write_str_value("name", self.name)
        writer.write_collection_of_object_values("values", self.values)
    

