from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .classifications_import_post_response_classification_changes import ClassificationsImportPostResponse_classificationChanges

@dataclass
class ClassificationsImportPostResponse(Parsable):
    # The classificationChanges property
    classification_changes: Optional[ClassificationsImportPostResponse_classificationChanges] = None
    # The classification system name.Max length: 200
    classification_system_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassificationsImportPostResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassificationsImportPostResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassificationsImportPostResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .classifications_import_post_response_classification_changes import ClassificationsImportPostResponse_classificationChanges

        from .classifications_import_post_response_classification_changes import ClassificationsImportPostResponse_classificationChanges

        fields: dict[str, Callable[[Any], None]] = {
            "classificationChanges": lambda n : setattr(self, 'classification_changes', n.get_object_value(ClassificationsImportPostResponse_classificationChanges)),
            "classificationSystemName": lambda n : setattr(self, 'classification_system_name', n.get_str_value()),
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
        writer.write_object_value("classificationChanges", self.classification_changes)
        writer.write_str_value("classificationSystemName", self.classification_system_name)
    

