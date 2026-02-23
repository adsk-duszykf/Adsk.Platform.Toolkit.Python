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
    from .takeoff_items.takeoff_items_request_builder import TakeoffItemsRequestBuilder
    from .takeoff_types.takeoff_types_request_builder import TakeoffTypesRequestBuilder
    from .with_package_get_response import WithPackageGetResponse
    from .with_package_patch_request_body import WithPackagePatchRequestBody
    from .with_package_patch_response import WithPackagePatchResponse

class WithPackageItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/takeoff/v1/projects/{projectId}/packages/{packageId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithPackageItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/takeoff/v1/projects/{projectId}/packages/{packageId}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[WithPackageGetResponse]:
        """
        Retrieves a specified takeoff package.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithPackageGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_package_get_response import WithPackageGetResponse

        return await self.request_adapter.send_async(request_info, WithPackageGetResponse, None)
    
    async def patch(self,body: WithPackagePatchRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[WithPackagePatchResponse]:
        """
        Updates the name of a takeoff package for a project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithPackagePatchResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_patch_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_package_patch_response import WithPackagePatchResponse

        return await self.request_adapter.send_async(request_info, WithPackagePatchResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Retrieves a specified takeoff package.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_patch_request_information(self,body: WithPackagePatchRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Updates the name of a takeoff package for a project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.PATCH, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> WithPackageItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithPackageItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithPackageItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def takeoff_items(self) -> TakeoffItemsRequestBuilder:
        """
        The takeoffItems property
        """
        from .takeoff_items.takeoff_items_request_builder import TakeoffItemsRequestBuilder

        return TakeoffItemsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def takeoff_types(self) -> TakeoffTypesRequestBuilder:
        """
        The takeoffTypes property
        """
        from .takeoff_types.takeoff_types_request_builder import TakeoffTypesRequestBuilder

        return TakeoffTypesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithPackageItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WithPackageItemRequestBuilderPatchRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

