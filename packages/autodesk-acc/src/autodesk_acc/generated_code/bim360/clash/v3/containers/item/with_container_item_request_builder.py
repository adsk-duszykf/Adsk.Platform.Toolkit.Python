from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .clashes.clashes_request_builder import ClashesRequestBuilder
    from .modelsets.modelsets_request_builder import ModelsetsRequestBuilder
    from .tests.tests_request_builder import TestsRequestBuilder

class WithContainerItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bim360/clash/v3/containers/{containerId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithContainerItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bim360/clash/v3/containers/{containerId}", path_parameters)
    
    @property
    def clashes(self) -> ClashesRequestBuilder:
        """
        The clashes property
        """
        from .clashes.clashes_request_builder import ClashesRequestBuilder

        return ClashesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def modelsets(self) -> ModelsetsRequestBuilder:
        """
        The modelsets property
        """
        from .modelsets.modelsets_request_builder import ModelsetsRequestBuilder

        return ModelsetsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def tests(self) -> TestsRequestBuilder:
        """
        The tests property
        """
        from .tests.tests_request_builder import TestsRequestBuilder

        return TestsRequestBuilder(self.request_adapter, self.path_parameters)
    

