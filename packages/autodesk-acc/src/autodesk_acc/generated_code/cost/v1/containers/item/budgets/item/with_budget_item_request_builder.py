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
    from .with_budget_get_response import WithBudgetGetResponse
    from .with_budget_patch_request_body import WithBudgetPatchRequestBody
    from .with_budget_patch_response import WithBudgetPatchResponse

class WithBudgetItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/budgets/{budgetId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithBudgetItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/budgets/{budgetId}{?force*,include*}", path_parameters)
    
    async def delete(self,request_configuration: Optional[RequestConfiguration[WithBudgetItemRequestBuilderDeleteQueryParameters]] = None) -> None:
        """
        Deletes a budget.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: None
        """
        request_info = self.to_delete_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_no_response_content_async(request_info, None)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[WithBudgetItemRequestBuilderGetQueryParameters]] = None) -> Optional[WithBudgetGetResponse]:
        """
        Retrieves a budget specified by ID.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithBudgetGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_budget_get_response import WithBudgetGetResponse

        return await self.request_adapter.send_async(request_info, WithBudgetGetResponse, None)
    
    async def patch(self,body: WithBudgetPatchRequestBody, request_configuration: Optional[RequestConfiguration[WithBudgetItemRequestBuilderPatchQueryParameters]] = None) -> Optional[WithBudgetPatchResponse]:
        """
        Updates a budget.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithBudgetPatchResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_patch_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_budget_patch_response import WithBudgetPatchResponse

        return await self.request_adapter.send_async(request_info, WithBudgetPatchResponse, None)
    
    def to_delete_request_information(self,request_configuration: Optional[RequestConfiguration[WithBudgetItemRequestBuilderDeleteQueryParameters]] = None) -> RequestInformation:
        """
        Deletes a budget.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.DELETE, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        return request_info
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[WithBudgetItemRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves a budget specified by ID.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_patch_request_information(self,body: WithBudgetPatchRequestBody, request_configuration: Optional[RequestConfiguration[WithBudgetItemRequestBuilderPatchQueryParameters]] = None) -> RequestInformation:
        """
        Updates a budget.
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
    
    def with_url(self,raw_url: str) -> WithBudgetItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithBudgetItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithBudgetItemRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class WithBudgetItemRequestBuilderDeleteQueryParameters():
        """
        Deletes a budget.
        """
        # ``true``: This request forces an override of locked budgeting so the request can succeed. The ability to create, update, or delete budgets can be locked at the project level, and ``force`` enables administrators to override the lock. A locked budget. Only a project administrator is allowed to update, create, or delete budgets when locked.``false``: This request does not override locked budgeting.
        force: Optional[bool] = None

    
    @dataclass
    class WithBudgetItemRequestBuilderDeleteRequestConfiguration(RequestConfiguration[WithBudgetItemRequestBuilderDeleteQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WithBudgetItemRequestBuilderGetQueryParameters():
        """
        Retrieves a budget specified by ID.
        """
        # Include related items in the response. For example, ``include=attributes`` returns custom attributes representing the response's ``properties``. Possible values include: ``segments``, ``contract``, ``attributes``, ``compounded``.
        include: Optional[list[str]] = None

    
    @dataclass
    class WithBudgetItemRequestBuilderGetRequestConfiguration(RequestConfiguration[WithBudgetItemRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WithBudgetItemRequestBuilderPatchQueryParameters():
        """
        Updates a budget.
        """
        # ``true``: This request forces an override of locked budgeting so the request can succeed. The ability to create, update, or delete budgets can be locked at the project level, and ``force`` enables administrators to override the lock. A locked budget. Only a project administrator is allowed to update, create, or delete budgets when locked.``false``: This request does not override locked budgeting.
        force: Optional[bool] = None

    
    @dataclass
    class WithBudgetItemRequestBuilderPatchRequestConfiguration(RequestConfiguration[WithBudgetItemRequestBuilderPatchQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

