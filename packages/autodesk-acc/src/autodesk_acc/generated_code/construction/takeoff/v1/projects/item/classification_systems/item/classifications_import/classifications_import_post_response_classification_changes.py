from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ClassificationsImportPostResponse_classificationChanges(Parsable):
    # The number of classifications added by the import.
    added: Optional[int] = None
    # The number of classifications deleted by the import.
    deleted: Optional[int] = None
    # The number of classifications modified by the import.
    modified: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassificationsImportPostResponse_classificationChanges:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassificationsImportPostResponse_classificationChanges
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassificationsImportPostResponse_classificationChanges()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "added": lambda n : setattr(self, 'added', n.get_int_value()),
            "deleted": lambda n : setattr(self, 'deleted', n.get_int_value()),
            "modified": lambda n : setattr(self, 'modified', n.get_int_value()),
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
        writer.write_int_value("added", self.added)
        writer.write_int_value("deleted", self.deleted)
        writer.write_int_value("modified", self.modified)
    

