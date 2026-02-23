from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .item.with_segment_item_request_builder import WithSegmentItemRequestBuilder

class SegmentsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/segments
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SegmentsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/segments", path_parameters)
    
    def by_segment_id(self,segment_id: UUID) -> WithSegmentItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.cost.v1.containers.item.segments.item collection
        param segment_id: The segment ID. To obtain a segment ID, use `GET templates/:templateId/segments </en/docs/bim360/v1/reference/http/cost-segments-GET/>`_.
        Returns: WithSegmentItemRequestBuilder
        """
        if segment_id is None:
            raise TypeError("segment_id cannot be null.")
        from .item.with_segment_item_request_builder import WithSegmentItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["segmentId"] = segment_id
        return WithSegmentItemRequestBuilder(self.request_adapter, url_tpl_params)
    

