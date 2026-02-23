from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class SegmentsGetResponse_results(Parsable):
    # The date and time that the item was created, in ISO 8601 format.
    created_at: Optional[datetime.datetime] = None
    # The delimiter that follows the segment. Possible values are: ``none``, ``space``, ``point``, ``hyphen``, ``underscore``, ``tab``.
    delimiter: Optional[str] = None
    # The delimiter char after the segment. For example, ``.``, ``-``, ``_``.
    delimiter_char: Optional[str] = None
    # The ID of the segment in the budget code template.
    id: Optional[UUID] = None
    # The lock status of segment.
    is_locked: Optional[bool] = None
    # Whether the segment is variable length.
    is_variable_length: Optional[bool] = None
    # The number of characters allowed in the segment.
    length: Optional[float] = None
    # The name of the segment in budget code template.Max length: 1024
    name: Optional[str] = None
    # The order of the segment in the budget code template.
    position: Optional[float] = None
    # A code sample for the segment used to demonstrate how the segment looks when displayed.
    sample_code: Optional[str] = None
    # The ID of the budget code template.
    template_id: Optional[UUID] = None
    # The segment type. Possible values: ``code``, ``column``, or ``info``. Code segments are displayed as part of the budget code. Column segments are displayed in a separate column. Info segments are not displayed.
    type: Optional[str] = None
    # The date and time that the item was last updated, in ISO 8601 format.
    updated_at: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SegmentsGetResponse_results:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SegmentsGetResponse_results
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SegmentsGetResponse_results()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "delimiter": lambda n : setattr(self, 'delimiter', n.get_str_value()),
            "delimiterChar": lambda n : setattr(self, 'delimiter_char', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_uuid_value()),
            "isLocked": lambda n : setattr(self, 'is_locked', n.get_bool_value()),
            "isVariableLength": lambda n : setattr(self, 'is_variable_length', n.get_bool_value()),
            "length": lambda n : setattr(self, 'length', n.get_float_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "position": lambda n : setattr(self, 'position', n.get_float_value()),
            "sampleCode": lambda n : setattr(self, 'sample_code', n.get_str_value()),
            "templateId": lambda n : setattr(self, 'template_id', n.get_uuid_value()),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_datetime_value()),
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
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("delimiter", self.delimiter)
        writer.write_str_value("delimiterChar", self.delimiter_char)
        writer.write_uuid_value("id", self.id)
        writer.write_bool_value("isLocked", self.is_locked)
        writer.write_bool_value("isVariableLength", self.is_variable_length)
        writer.write_float_value("length", self.length)
        writer.write_str_value("name", self.name)
        writer.write_float_value("position", self.position)
        writer.write_str_value("sampleCode", self.sample_code)
        writer.write_uuid_value("templateId", self.template_id)
        writer.write_str_value("type", self.type)
        writer.write_datetime_value("updatedAt", self.updated_at)
    

