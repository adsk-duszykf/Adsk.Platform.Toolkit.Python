from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ProgressGetResponse_results_actionBy(Parsable):
    """
    Information about the user recorded when the step status is ``SUBMITTED`` or ``VOID``. In the Reviews UI, these statuses occur when a participant submits their decision or when a step is voided.
    """
    # The Autodesk ID of the user. To find details about the user, call `GET users/:Id </en/docs/acc/v1/reference/http/admin-projectsprojectId-users-userId-GET/>`_.
    autodesk_id: Optional[str] = None
    # The name of a user.
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProgressGetResponse_results_actionBy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProgressGetResponse_results_actionBy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProgressGetResponse_results_actionBy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "autodeskId": lambda n : setattr(self, 'autodesk_id', n.get_str_value()),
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
        writer.write_str_value("autodeskId", self.autodesk_id)
        writer.write_str_value("name", self.name)
    

