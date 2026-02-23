from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .versions_get_response_results_approve_status_value import VersionsGetResponse_results_approveStatus_value

@dataclass
class VersionsGetResponse_results_approveStatus(Parsable):
    """
    The approval status assigned to the file during the review.
    """
    # The ID of the approval status.
    id: Optional[str] = None
    # The custom label assigned to the approval status.Max length: 255
    label: Optional[str] = None
    # The internal value representing the approval status outcome. Possible values: ``APPROVED``, ``REJECTED``.
    value: Optional[VersionsGetResponse_results_approveStatus_value] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VersionsGetResponse_results_approveStatus:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VersionsGetResponse_results_approveStatus
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VersionsGetResponse_results_approveStatus()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .versions_get_response_results_approve_status_value import VersionsGetResponse_results_approveStatus_value

        from .versions_get_response_results_approve_status_value import VersionsGetResponse_results_approveStatus_value

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "label": lambda n : setattr(self, 'label', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_enum_value(VersionsGetResponse_results_approveStatus_value)),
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
        writer.write_str_value("id", self.id)
        writer.write_str_value("label", self.label)
        writer.write_enum_value("value", self.value)
    

