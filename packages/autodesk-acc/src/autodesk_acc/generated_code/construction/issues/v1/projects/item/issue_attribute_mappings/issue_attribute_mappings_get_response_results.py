from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .issue_attribute_mappings_get_response_results_mapped_item_type import IssueAttributeMappingsGetResponse_results_mappedItemType

@dataclass
class IssueAttributeMappingsGetResponse_results(Parsable):
    # The ID of the custom attribute definition.
    attribute_definition_id: Optional[UUID] = None
    # Not relevant
    container_id: Optional[UUID] = None
    # The date and time the custom attribute mapping was created, in the following format: YYYY-MM-DDThh:mm:ss.sz.
    created_at: Optional[datetime.datetime] = None
    # The Autodesk ID of the user who created the custom attribute mapping.
    created_by: Optional[str] = None
    # The date and time the custom attribute mapping was deleted, in the following format: YYYY-MM-DDThh:mm:ss.sz.
    deleted_at: Optional[datetime.datetime] = None
    # The Autodesk ID of the user who deleted the custom attribute mapping.
    deleted_by: Optional[str] = None
    # The ID of the custom attribute mapping.
    id: Optional[UUID] = None
    # The ID of the item (type, or subtype) the custom attribute is mapped to.
    mapped_item_id: Optional[UUID] = None
    # The type of item the custom attribute is mapped to.Possible values:``issueType`` - this corresponds to ``Issue Category`` in the UI.``issueSubtype`` - this corresponds to ``Issue Type`` in the UI.Note that ``issueSubtype``'s inherit ``issueType``'s.
    mapped_item_type: Optional[IssueAttributeMappingsGetResponse_results_mappedItemType] = None
    # The order that the custom attributes were mapped to the item (type, subtype). This is only relevant to non-inherited mappings.
    order: Optional[int] = None
    # Not relevant
    permitted_actions: Optional[list[str]] = None
    # Not relevant
    permitted_attributes: Optional[list[str]] = None
    # The last date and time the custom attribute mapping was updated, in the following format: YYYY-MM-DDThh:mm:ss.sz.
    updated_at: Optional[datetime.datetime] = None
    # The Autodesk ID of the user who last updated the custom attribute mapping.
    updated_by: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> IssueAttributeMappingsGetResponse_results:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: IssueAttributeMappingsGetResponse_results
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return IssueAttributeMappingsGetResponse_results()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .issue_attribute_mappings_get_response_results_mapped_item_type import IssueAttributeMappingsGetResponse_results_mappedItemType

        from .issue_attribute_mappings_get_response_results_mapped_item_type import IssueAttributeMappingsGetResponse_results_mappedItemType

        fields: dict[str, Callable[[Any], None]] = {
            "attributeDefinitionId": lambda n : setattr(self, 'attribute_definition_id', n.get_uuid_value()),
            "containerId": lambda n : setattr(self, 'container_id', n.get_uuid_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "createdBy": lambda n : setattr(self, 'created_by', n.get_str_value()),
            "deletedAt": lambda n : setattr(self, 'deleted_at', n.get_datetime_value()),
            "deletedBy": lambda n : setattr(self, 'deleted_by', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "mappedItemId": lambda n : setattr(self, 'mapped_item_id', n.get_uuid_value()),
            "mappedItemType": lambda n : setattr(self, 'mapped_item_type', n.get_enum_value(IssueAttributeMappingsGetResponse_results_mappedItemType)),
            "order": lambda n : setattr(self, 'order', n.get_int_value()),
            "permittedActions": lambda n : setattr(self, 'permitted_actions', n.get_collection_of_primitive_values(str)),
            "permittedAttributes": lambda n : setattr(self, 'permitted_attributes', n.get_collection_of_primitive_values(str)),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_datetime_value()),
            "updatedBy": lambda n : setattr(self, 'updated_by', n.get_str_value()),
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
        writer.write_uuid_value("attributeDefinitionId", self.attribute_definition_id)
        writer.write_uuid_value("containerId", self.container_id)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("createdBy", self.created_by)
        writer.write_datetime_value("deletedAt", self.deleted_at)
        writer.write_str_value("deletedBy", self.deleted_by)
        writer.write_uuid_value("id", self.id)
        writer.write_uuid_value("mappedItemId", self.mapped_item_id)
        writer.write_enum_value("mappedItemType", self.mapped_item_type)
        writer.write_int_value("order", self.order)
        writer.write_collection_of_primitive_values("permittedActions", self.permitted_actions)
        writer.write_collection_of_primitive_values("permittedAttributes", self.permitted_attributes)
        writer.write_datetime_value("updatedAt", self.updated_at)
        writer.write_str_value("updatedBy", self.updated_by)
    

