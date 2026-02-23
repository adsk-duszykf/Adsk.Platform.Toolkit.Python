from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .approval_statuses_get_response_results_approval_status_value import ApprovalStatusesGetResponse_results_approvalStatus_value

@dataclass
class ApprovalStatusesGetResponse_results_approvalStatus(Parsable):
    """
    The file’s approval status within a specific review.
    """
    # The ID of the approval status option.
    id: Optional[str] = None
    # The custom text used to describe the approval status.Max length: 255
    label: Optional[str] = None
    # The value of the approval status. Possible values: ``APPROVED``, ``REJECTED``, ``IN_REVIEW``.
    value: Optional[ApprovalStatusesGetResponse_results_approvalStatus_value] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ApprovalStatusesGetResponse_results_approvalStatus:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ApprovalStatusesGetResponse_results_approvalStatus
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ApprovalStatusesGetResponse_results_approvalStatus()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .approval_statuses_get_response_results_approval_status_value import ApprovalStatusesGetResponse_results_approvalStatus_value

        from .approval_statuses_get_response_results_approval_status_value import ApprovalStatusesGetResponse_results_approvalStatus_value

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "label": lambda n : setattr(self, 'label', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_enum_value(ApprovalStatusesGetResponse_results_approvalStatus_value)),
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
    

