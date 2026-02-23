from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from .clashes.clashes_request_builder import ClashesRequestBuilder
    from .clashes_assign.clashes_assign_request_builder import ClashesAssignRequestBuilder
    from .clashes_close.clashes_close_request_builder import ClashesCloseRequestBuilder
    from .resources.resources_request_builder import ResourcesRequestBuilder
    from .with_test_get_response import WithTestGetResponse

class WithTestItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bim360/clash/v3/containers/{containerId}/tests/{testId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithTestItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bim360/clash/v3/containers/{containerId}/tests/{testId}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[WithTestGetResponse]:
        """
        Returns the requested clash test object.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithTestGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_test_get_response import WithTestGetResponse

        return await self.request_adapter.send_async(request_info, WithTestGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Returns the requested clash test object.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithTestItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithTestItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithTestItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def clashes(self) -> ClashesRequestBuilder:
        """
        The clashes property
        """
        from .clashes.clashes_request_builder import ClashesRequestBuilder

        return ClashesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def clashes_assign(self) -> ClashesAssignRequestBuilder:
        """
        The clashesAssign property
        """
        from .clashes_assign.clashes_assign_request_builder import ClashesAssignRequestBuilder

        return ClashesAssignRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def clashes_close(self) -> ClashesCloseRequestBuilder:
        """
        The clashesClose property
        """
        from .clashes_close.clashes_close_request_builder import ClashesCloseRequestBuilder

        return ClashesCloseRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def resources(self) -> ResourcesRequestBuilder:
        """
        The resources property
        """
        from .resources.resources_request_builder import ResourcesRequestBuilder

        return ResourcesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithTestItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

