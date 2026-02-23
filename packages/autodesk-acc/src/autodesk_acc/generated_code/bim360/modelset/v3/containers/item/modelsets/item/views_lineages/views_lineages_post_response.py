from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .views_lineages_post_response_model_set_views import ViewsLineagesPostResponse_modelSetViews
    from .views_lineages_post_response_page import ViewsLineagesPostResponse_page

@dataclass
class ViewsLineagesPostResponse(Parsable):
    # The list of model set views.
    model_set_views: Optional[list[ViewsLineagesPostResponse_modelSetViews]] = None
    # Paging information associated with a paging response.
    page: Optional[ViewsLineagesPostResponse_page] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ViewsLineagesPostResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ViewsLineagesPostResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ViewsLineagesPostResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .views_lineages_post_response_model_set_views import ViewsLineagesPostResponse_modelSetViews
        from .views_lineages_post_response_page import ViewsLineagesPostResponse_page

        from .views_lineages_post_response_model_set_views import ViewsLineagesPostResponse_modelSetViews
        from .views_lineages_post_response_page import ViewsLineagesPostResponse_page

        fields: dict[str, Callable[[Any], None]] = {
            "modelSetViews": lambda n : setattr(self, 'model_set_views', n.get_collection_of_object_values(ViewsLineagesPostResponse_modelSetViews)),
            "page": lambda n : setattr(self, 'page', n.get_object_value(ViewsLineagesPostResponse_page)),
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
        writer.write_collection_of_object_values("modelSetViews", self.model_set_views)
        writer.write_object_value("page", self.page)
    

