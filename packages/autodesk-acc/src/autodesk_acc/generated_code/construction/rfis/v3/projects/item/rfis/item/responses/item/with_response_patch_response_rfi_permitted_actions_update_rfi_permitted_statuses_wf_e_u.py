from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_permitted_attributes import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_permittedAttributes
    from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_required_attributes import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_requiredAttributes
    from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_status import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_status

@dataclass
class WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU(Parsable):
    # The maximum number of users that can be assigned to this RFI.
    max_assignees: Optional[int] = None
    # The list of attributes that the user is optionally allowed to include when updating or creating the RFI in the specified status.
    permitted_attributes: Optional[list[WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_permittedAttributes]] = None
    # The list of attributes that are required when creating or updating an RFI.
    required_attributes: Optional[list[WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_requiredAttributes]] = None
    # The current response status of the RFI for a multi-reviewer workflow (EMEA):Possible values:``draft``, ``submitted``, ``openRev1`` (manager), ``openRev2`` (reviewer), ``answeredRev1``, ``answeredManager``, ``closed``, ``void``.For more information about workflows, see `About RFI Workflows – Autodesk Help <https://help.autodesk.com/view/BUILD/ENU/?guid=RFI_Types>`_.
    status: Optional[WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_status] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_permitted_attributes import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_permittedAttributes
        from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_required_attributes import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_requiredAttributes
        from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_status import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_status

        from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_permitted_attributes import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_permittedAttributes
        from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_required_attributes import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_requiredAttributes
        from .with_response_patch_response_rfi_permitted_actions_update_rfi_permitted_statuses_wf_e_u_status import WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_status

        fields: dict[str, Callable[[Any], None]] = {
            "maxAssignees": lambda n : setattr(self, 'max_assignees', n.get_int_value()),
            "permittedAttributes": lambda n : setattr(self, 'permitted_attributes', n.get_collection_of_object_values(WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_permittedAttributes)),
            "requiredAttributes": lambda n : setattr(self, 'required_attributes', n.get_collection_of_object_values(WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_requiredAttributes)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(WithResponsePatchResponse_rfi_permittedActions_updateRfi_permittedStatuses_wfEU_status)),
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
        writer.write_int_value("maxAssignees", self.max_assignees)
        writer.write_collection_of_object_values("permittedAttributes", self.permitted_attributes)
        writer.write_collection_of_object_values("requiredAttributes", self.required_attributes)
        writer.write_enum_value("status", self.status)
    

