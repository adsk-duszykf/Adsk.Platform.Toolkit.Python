from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_index_item_request_builder import WithIndexItemRequestBuilder

class IndexesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/index/v2/projects/{projectId}/indexes
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new IndexesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/index/v2/projects/{projectId}/indexes", path_parameters)
    
    def by_index_id(self,index_id: str) -> WithIndexItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.index.v2.projects.item.indexes.item collection
        param index_id: The index ID.
        Returns: WithIndexItemRequestBuilder
        """
        if index_id is None:
            raise TypeError("index_id cannot be null.")
        from .item.with_index_item_request_builder import WithIndexItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["indexId"] = index_id
        return WithIndexItemRequestBuilder(self.request_adapter, url_tpl_params)
    

