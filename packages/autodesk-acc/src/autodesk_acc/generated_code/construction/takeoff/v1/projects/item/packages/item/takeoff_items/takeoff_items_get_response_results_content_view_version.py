from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

@dataclass
class TakeoffItemsGetResponse_results_contentView_version(Parsable):
    """
    The content view version.
    """
    # The 3D model ID.
    model_identifier: Optional[str] = None
    # The 2D sheet ID.
    sheet_identifier: Optional[UUID] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TakeoffItemsGetResponse_results_contentView_version:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TakeoffItemsGetResponse_results_contentView_version
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TakeoffItemsGetResponse_results_contentView_version()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "Model identifier": lambda n : setattr(self, 'model_identifier', n.get_str_value()),
            "Sheet identifier": lambda n : setattr(self, 'sheet_identifier', n.get_uuid_value()),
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
        writer.write_str_value("Model identifier", self.model_identifier)
        writer.write_uuid_value("Sheet identifier", self.sheet_identifier)
    

