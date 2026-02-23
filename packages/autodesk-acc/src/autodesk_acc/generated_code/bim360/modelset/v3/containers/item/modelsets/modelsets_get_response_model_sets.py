from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class ModelsetsGetResponse_modelSets(Parsable):
    # The GUID that uniquely identifies the container.
    container_id: Optional[UUID] = None
    # The unique identifier of the user who created the model set.
    created_by: Optional[str] = None
    # The date and time that the model set was created.
    created_time: Optional[datetime.datetime] = None
    # Additional information about the model set.
    description: Optional[str] = None
    # Indicates whether the model set is deleted.
    is_deleted: Optional[bool] = None
    # Indicates if new versions are created for model set changes.
    is_disabled: Optional[bool] = None
    # The GUID that uniquely identifies the model set.
    model_set_id: Optional[UUID] = None
    # The name of the model set.
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ModelsetsGetResponse_modelSets:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ModelsetsGetResponse_modelSets
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ModelsetsGetResponse_modelSets()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "containerId": lambda n : setattr(self, 'container_id', n.get_uuid_value()),
            "createdBy": lambda n : setattr(self, 'created_by', n.get_str_value()),
            "createdTime": lambda n : setattr(self, 'created_time', n.get_datetime_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "isDeleted": lambda n : setattr(self, 'is_deleted', n.get_bool_value()),
            "isDisabled": lambda n : setattr(self, 'is_disabled', n.get_bool_value()),
            "modelSetId": lambda n : setattr(self, 'model_set_id', n.get_uuid_value()),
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
        writer.write_uuid_value("containerId", self.container_id)
        writer.write_str_value("createdBy", self.created_by)
        writer.write_datetime_value("createdTime", self.created_time)
        writer.write_str_value("description", self.description)
        writer.write_bool_value("isDeleted", self.is_deleted)
        writer.write_bool_value("isDisabled", self.is_disabled)
        writer.write_uuid_value("modelSetId", self.model_set_id)
        writer.write_str_value("name", self.name)
    

