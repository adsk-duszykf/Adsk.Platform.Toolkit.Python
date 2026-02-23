from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ContentViewsGetResponse_results_view_ModelView(Parsable):
    """
    The 3D model view.
    """
    # The URN of the 3D model view.To learn how to use this attribute to retrieve details of the 3D model, see the `Takeoff Extract Inventory </en/docs/acc/v1/tutorials/takeoff/takeoff-extract-inventory>`_ tutorial.
    lineage_urn: Optional[str] = None
    # The name of the 3D model view.
    view_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ContentViewsGetResponse_results_view_ModelView:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ContentViewsGetResponse_results_view_ModelView
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ContentViewsGetResponse_results_view_ModelView()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "lineageUrn": lambda n : setattr(self, 'lineage_urn', n.get_str_value()),
            "viewName": lambda n : setattr(self, 'view_name', n.get_str_value()),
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
        writer.write_str_value("viewName", self.view_name)
    

