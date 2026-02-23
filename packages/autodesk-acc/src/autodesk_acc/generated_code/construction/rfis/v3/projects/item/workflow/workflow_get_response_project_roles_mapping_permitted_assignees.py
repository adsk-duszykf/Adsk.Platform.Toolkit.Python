from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .workflow_get_response_project_roles_mapping_permitted_assignees_type import WorkflowGetResponse_projectRolesMapping_permittedAssignees_type

@dataclass
class WorkflowGetResponse_projectRolesMapping_permittedAssignees(Parsable):
    # The Autodesk ID of the user, company, or role.To find details about users, call `GET users </en/docs/acc/v1/reference/http/admin-projectsprojectId-users-GET>`_, to find details about companies, call `GET companies <en/docs/acc/v1/reference/http/projects-:project_id-companies-GET/>`_.Note that we do not currently support finding details about roles for a project.
    id: Optional[str] = None
    # The type of assignee. Possible values: ``user``, ``company``, ``role``.
    type: Optional[WorkflowGetResponse_projectRolesMapping_permittedAssignees_type] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WorkflowGetResponse_projectRolesMapping_permittedAssignees:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WorkflowGetResponse_projectRolesMapping_permittedAssignees
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WorkflowGetResponse_projectRolesMapping_permittedAssignees()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .workflow_get_response_project_roles_mapping_permitted_assignees_type import WorkflowGetResponse_projectRolesMapping_permittedAssignees_type

        from .workflow_get_response_project_roles_mapping_permitted_assignees_type import WorkflowGetResponse_projectRolesMapping_permittedAssignees_type

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(WorkflowGetResponse_projectRolesMapping_permittedAssignees_type)),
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
        writer.write_enum_value("type", self.type)
    

