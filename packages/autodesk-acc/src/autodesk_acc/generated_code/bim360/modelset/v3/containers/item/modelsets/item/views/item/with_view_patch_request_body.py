from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .with_view_patch_request_body_new_definition import WithViewPatchRequestBody_newDefinition
    from .with_view_patch_request_body_old_definition import WithViewPatchRequestBody_oldDefinition

@dataclass
class WithViewPatchRequestBody(Parsable):
    # The new definition of models in a model set view, which is used to track the same models through time. Min items: 1 Max items: 1000.
    new_definition: Optional[list[WithViewPatchRequestBody_newDefinition]] = None
    # The new description of the view. Min length: 1 Max length: 1024.
    new_description: Optional[str] = None
    # Determines whether the view is only accessible to its creator.
    new_is_private: Optional[bool] = None
    # The new name of the view. Min length: 1 Max length: 64.
    new_name: Optional[str] = None
    # The old definition of models in a model set view, which is used to track the same models through time. Min items: 1 Max items: 1000.
    old_definition: Optional[list[WithViewPatchRequestBody_oldDefinition]] = None
    # The current description of the view. Min length: 1 Max length: 1024.
    old_description: Optional[str] = None
    # Determines whether the view is only accessible to its creator.
    old_is_private: Optional[bool] = None
    # The current name of the view. Min length: 1 Max length: 64.
    old_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WithViewPatchRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WithViewPatchRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WithViewPatchRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .with_view_patch_request_body_new_definition import WithViewPatchRequestBody_newDefinition
        from .with_view_patch_request_body_old_definition import WithViewPatchRequestBody_oldDefinition

        from .with_view_patch_request_body_new_definition import WithViewPatchRequestBody_newDefinition
        from .with_view_patch_request_body_old_definition import WithViewPatchRequestBody_oldDefinition

        fields: dict[str, Callable[[Any], None]] = {
            "newDefinition": lambda n : setattr(self, 'new_definition', n.get_collection_of_object_values(WithViewPatchRequestBody_newDefinition)),
            "newDescription": lambda n : setattr(self, 'new_description', n.get_str_value()),
            "newIsPrivate": lambda n : setattr(self, 'new_is_private', n.get_bool_value()),
            "newName": lambda n : setattr(self, 'new_name', n.get_str_value()),
            "oldDefinition": lambda n : setattr(self, 'old_definition', n.get_collection_of_object_values(WithViewPatchRequestBody_oldDefinition)),
            "oldDescription": lambda n : setattr(self, 'old_description', n.get_str_value()),
            "oldIsPrivate": lambda n : setattr(self, 'old_is_private', n.get_bool_value()),
            "oldName": lambda n : setattr(self, 'old_name', n.get_str_value()),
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
        writer.write_collection_of_object_values("newDefinition", self.new_definition)
        writer.write_str_value("newDescription", self.new_description)
        writer.write_bool_value("newIsPrivate", self.new_is_private)
        writer.write_str_value("newName", self.new_name)
        writer.write_collection_of_object_values("oldDefinition", self.old_definition)
        writer.write_str_value("oldDescription", self.old_description)
        writer.write_bool_value("oldIsPrivate", self.old_is_private)
        writer.write_str_value("oldName", self.old_name)
    

