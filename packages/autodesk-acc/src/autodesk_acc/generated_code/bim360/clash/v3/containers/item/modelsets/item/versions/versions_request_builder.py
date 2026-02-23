from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_version_item_request_builder import WithVersionItemRequestBuilder

class VersionsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bim360/clash/v3/containers/{containerId}/modelsets/{modelSetId}/versions
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new VersionsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bim360/clash/v3/containers/{containerId}/modelsets/{modelSetId}/versions", path_parameters)
    
    def by_version(self,version: int) -> WithVersionItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.bim360.clash.v3.containers.item.modelsets.item.versions.item collection
        param version: The model set version number.
        Returns: WithVersionItemRequestBuilder
        """
        if version is None:
            raise TypeError("version cannot be null.")
        from .item.with_version_item_request_builder import WithVersionItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["version"] = version
        return WithVersionItemRequestBuilder(self.request_adapter, url_tpl_params)
    

