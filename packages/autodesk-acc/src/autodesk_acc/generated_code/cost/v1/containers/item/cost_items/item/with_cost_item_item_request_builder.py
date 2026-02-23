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
    from .sub_cost_items.sub_cost_items_request_builder import SubCostItemsRequestBuilder
    from .sub_cost_items_copy.sub_cost_items_copy_request_builder import SubCostItemsCopyRequestBuilder
    from .with_cost_item_get_response import WithCostItemGetResponse
    from .with_cost_item_patch_request_body import WithCostItemPatchRequestBody
    from .with_cost_item_patch_response import WithCostItemPatchResponse

class WithCostItemItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/cost-items/{costItemId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCostItemItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/cost-items/{costItemId}{?include*}", path_parameters)
    
    async def delete(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> None:
        """
        Deletes an existing cost item.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: None
        """
        request_info = self.to_delete_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_no_response_content_async(request_info, None)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[WithCostItemItemRequestBuilderGetQueryParameters]] = None) -> Optional[WithCostItemGetResponse]:
        """
        Gets a cost item specified by ID. The returned item includes details.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithCostItemGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_cost_item_get_response import WithCostItemGetResponse

        return await self.request_adapter.send_async(request_info, WithCostItemGetResponse, None)
    
    async def patch(self,body: WithCostItemPatchRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[WithCostItemPatchResponse]:
        """
        Updates an existing cost item
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithCostItemPatchResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_patch_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_cost_item_patch_response import WithCostItemPatchResponse

        return await self.request_adapter.send_async(request_info, WithCostItemPatchResponse, None)
    
    def to_delete_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Deletes an existing cost item.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.DELETE, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        return request_info
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[WithCostItemItemRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Gets a cost item specified by ID. The returned item includes details.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_patch_request_information(self,body: WithCostItemPatchRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Updates an existing cost item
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
    
    def with_url(self,raw_url: str) -> WithCostItemItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithCostItemItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithCostItemItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def sub_cost_items(self) -> SubCostItemsRequestBuilder:
        """
        The subCostItems property
        """
        from .sub_cost_items.sub_cost_items_request_builder import SubCostItemsRequestBuilder

        return SubCostItemsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def sub_cost_items_copy(self) -> SubCostItemsCopyRequestBuilder:
        """
        The subCostItemsCopy property
        """
        from .sub_cost_items_copy.sub_cost_items_copy_request_builder import SubCostItemsCopyRequestBuilder

        return SubCostItemsCopyRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithCostItemItemRequestBuilderDeleteRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WithCostItemItemRequestBuilderGetQueryParameters():
        """
        Gets a cost item specified by ID. The returned item includes details.
        """
        # A list of resources related to the returned cost items to include in the response. Resources can have a maximum length of 100. For example, ``include=changeOrders`` returns the change orders that contain each cost item. ``include=attributes`` returns custom attributes, which represent the ``properties`` in the response. Possible values: ``budget``, ``changeOrders``, ``subCostItems``, ``attributes``.
        include: Optional[list[str]] = None

    
    @dataclass
    class WithCostItemItemRequestBuilderGetRequestConfiguration(RequestConfiguration[WithCostItemItemRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WithCostItemItemRequestBuilderPatchRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

