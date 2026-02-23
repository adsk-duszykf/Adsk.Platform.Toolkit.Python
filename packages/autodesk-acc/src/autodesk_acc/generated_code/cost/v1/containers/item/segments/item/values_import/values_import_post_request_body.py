from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .values_import_post_request_body_data import ValuesImportPostRequestBody_data

@dataclass
class ValuesImportPostRequestBody(Parsable):
    # ``true`` append the imported segment values to the existing values.``false`` purge the existing segment values and replace them with the imported values.
    append: Optional[bool] = None
    # A list of segment values.
    data: Optional[list[ValuesImportPostRequestBody_data]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ValuesImportPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ValuesImportPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ValuesImportPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .values_import_post_request_body_data import ValuesImportPostRequestBody_data

        from .values_import_post_request_body_data import ValuesImportPostRequestBody_data

        fields: dict[str, Callable[[Any], None]] = {
            "append": lambda n : setattr(self, 'append', n.get_bool_value()),
            "data": lambda n : setattr(self, 'data', n.get_collection_of_object_values(ValuesImportPostRequestBody_data)),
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
        writer.write_bool_value("append", self.append)
        writer.write_collection_of_object_values("data", self.data)
    

