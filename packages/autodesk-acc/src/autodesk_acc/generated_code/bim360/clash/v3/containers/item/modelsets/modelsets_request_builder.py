from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union
from uuid import UUID

if TYPE_CHECKING:
    from .item.with_model_set_item_request_builder import WithModelSetItemRequestBuilder

class ModelsetsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bim360/clash/v3/containers/{containerId}/modelsets
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ModelsetsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bim360/clash/v3/containers/{containerId}/modelsets", path_parameters)
    
    def by_model_set_id(self,model_set_id: UUID) -> WithModelSetItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.bim360.clash.v3.containers.item.modelsets.item collection
        param model_set_id: The GUID that uniquely identifies the model set.
        Returns: WithModelSetItemRequestBuilder
        """
        if model_set_id is None:
            raise TypeError("model_set_id cannot be null.")
        from .item.with_model_set_item_request_builder import WithModelSetItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["modelSetId"] = model_set_id
        return WithModelSetItemRequestBuilder(self.request_adapter, url_tpl_params)
    

