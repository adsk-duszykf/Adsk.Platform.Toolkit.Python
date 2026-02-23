from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ViewsLineagesPostResponse_modelSetViews_definition(Parsable):
    # The lineage URN of the seed file or document lineage to track with this view. Min length: 1 Max length: 80.
    lineage_urn: Optional[str] = None
    # The name of the viewable in the Model Derivative manifest to track along the seed file lineage. This value is ignored if ``lineageUrn`` is the URN of a BIM360 Docs Plans folder document. Min length: 1 Max length: 430.
    viewable_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ViewsLineagesPostResponse_modelSetViews_definition:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ViewsLineagesPostResponse_modelSetViews_definition
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ViewsLineagesPostResponse_modelSetViews_definition()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "lineageUrn": lambda n : setattr(self, 'lineage_urn', n.get_str_value()),
            "viewableName": lambda n : setattr(self, 'viewable_name', n.get_str_value()),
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
        writer.write_str_value("lineageUrn", self.lineage_urn)
        writer.write_str_value("viewableName", self.viewable_name)
    

