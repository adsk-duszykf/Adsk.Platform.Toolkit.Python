from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class SheetsBatchRestorePostResponse_errors(Parsable):
    # The code of the error.
    code: Optional[str] = None
    # Details about the error.
    detail: Optional[str] = None
    # The ID of the sheet that was not restored.
    sheet_id: Optional[UUID] = None
    # The title of the error.
    title: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SheetsBatchRestorePostResponse_errors:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SheetsBatchRestorePostResponse_errors
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SheetsBatchRestorePostResponse_errors()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "code": lambda n : setattr(self, 'code', n.get_str_value()),
            "detail": lambda n : setattr(self, 'detail', n.get_str_value()),
            "sheetId": lambda n : setattr(self, 'sheet_id', n.get_uuid_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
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
        writer.write_str_value("code", self.code)
        writer.write_str_value("detail", self.detail)
        writer.write_uuid_value("sheetId", self.sheet_id)
        writer.write_str_value("title", self.title)
    

