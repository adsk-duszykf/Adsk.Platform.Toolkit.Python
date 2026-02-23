from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .workflow_get_response_project_roles_mapping_permitted_assignees import WorkflowGetResponse_projectRolesMapping_permittedAssignees

@dataclass
class WorkflowGetResponse_projectRolesMapping(Parsable):
    # The name of the project role
    name: Optional[str] = None
    # A list of users, companies, or roles that can be assigned to this project role.
    permitted_assignees: Optional[list[WorkflowGetResponse_projectRolesMapping_permittedAssignees]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WorkflowGetResponse_projectRolesMapping:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WorkflowGetResponse_projectRolesMapping
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WorkflowGetResponse_projectRolesMapping()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .workflow_get_response_project_roles_mapping_permitted_assignees import WorkflowGetResponse_projectRolesMapping_permittedAssignees

        from .workflow_get_response_project_roles_mapping_permitted_assignees import WorkflowGetResponse_projectRolesMapping_permittedAssignees

        fields: dict[str, Callable[[Any], None]] = {
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "permittedAssignees": lambda n : setattr(self, 'permitted_assignees', n.get_collection_of_object_values(WorkflowGetResponse_projectRolesMapping_permittedAssignees)),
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
        writer.write_str_value("name", self.name)
        writer.write_collection_of_object_values("permittedAssignees", self.permitted_assignees)
    

