from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .containers.containers_request_builder import ContainersRequestBuilder
    from .utility.utility_request_builder import UtilityRequestBuilder

class V2RequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bim360/relationship/v2
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new V2RequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bim360/relationship/v2", path_parameters)
    
    @property
    def containers(self) -> ContainersRequestBuilder:
        """
        The containers property
        """
        from .containers.containers_request_builder import ContainersRequestBuilder

        return ContainersRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def utility(self) -> UtilityRequestBuilder:
        """
        The utility property
        """
        from .utility.utility_request_builder import UtilityRequestBuilder

        return UtilityRequestBuilder(self.request_adapter, self.path_parameters)
    

