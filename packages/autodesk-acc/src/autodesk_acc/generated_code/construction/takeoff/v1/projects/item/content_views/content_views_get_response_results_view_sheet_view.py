from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .content_views_get_response_results_view_sheet_view_calibration import ContentViewsGetResponse_results_view_SheetView_calibration

@dataclass
class ContentViewsGetResponse_results_view_SheetView(Parsable):
    """
    The 2D sheet view.
    """
    # The sheet view calibration details.
    calibration: Optional[ContentViewsGetResponse_results_view_SheetView_calibration] = None
    # The sheet view name.
    sheet_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ContentViewsGetResponse_results_view_SheetView:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ContentViewsGetResponse_results_view_SheetView
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ContentViewsGetResponse_results_view_SheetView()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .content_views_get_response_results_view_sheet_view_calibration import ContentViewsGetResponse_results_view_SheetView_calibration

        from .content_views_get_response_results_view_sheet_view_calibration import ContentViewsGetResponse_results_view_SheetView_calibration

        fields: dict[str, Callable[[Any], None]] = {
            "calibration": lambda n : setattr(self, 'calibration', n.get_object_value(ContentViewsGetResponse_results_view_SheetView_calibration)),
            "sheetName": lambda n : setattr(self, 'sheet_name', n.get_str_value()),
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
        writer.write_object_value("calibration", self.calibration)
        writer.write_str_value("sheetName", self.sheet_name)
    

