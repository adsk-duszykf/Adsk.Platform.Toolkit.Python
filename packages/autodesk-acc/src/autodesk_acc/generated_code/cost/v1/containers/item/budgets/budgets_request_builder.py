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
    from .budgets_get_response import BudgetsGetResponse
    from .budgets_post_request_body import BudgetsPostRequestBody
    from .budgets_post_response import BudgetsPostResponse
    from .item.with_budget_item_request_builder import WithBudgetItemRequestBuilder

class BudgetsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/budgets
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new BudgetsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/budgets{?filter%5Bcode%5D*,filter%5BexternalId%5D*,filter%5BexternalSystem%5D*,filter%5Bid%5D*,filter%5BlastModifiedSince%5D*,filter%5BrootId%5D*,force*,include*,limit*,offset*,sort*}", path_parameters)
    
    def by_budget_id(self,budget_id: str) -> WithBudgetItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.cost.v1.containers.item.budgets.item collection
        param budget_id: The budget ID.
        Returns: WithBudgetItemRequestBuilder
        """
        if budget_id is None:
            raise TypeError("budget_id cannot be null.")
        from .item.with_budget_item_request_builder import WithBudgetItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["budgetId"] = budget_id
        return WithBudgetItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[BudgetsRequestBuilderGetQueryParameters]] = None) -> Optional[BudgetsGetResponse]:
        """
        Returns all the budgets in a specific project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[BudgetsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .budgets_get_response import BudgetsGetResponse

        return await self.request_adapter.send_async(request_info, BudgetsGetResponse, None)
    
    async def post(self,body: BudgetsPostRequestBody, request_configuration: Optional[RequestConfiguration[BudgetsRequestBuilderPostQueryParameters]] = None) -> Optional[BudgetsPostResponse]:
        """
        Creates a budget in the specified project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[BudgetsPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .budgets_post_response import BudgetsPostResponse

        return await self.request_adapter.send_async(request_info, BudgetsPostResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[BudgetsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Returns all the budgets in a specific project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: BudgetsPostRequestBody, request_configuration: Optional[RequestConfiguration[BudgetsRequestBuilderPostQueryParameters]] = None) -> RequestInformation:
        """
        Creates a budget in the specified project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> BudgetsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: BudgetsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return BudgetsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class BudgetsRequestBuilderGetQueryParameters():
        """
        Returns all the budgets in a specific project.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "filtercode":
                return "filter%5Bcode%5D"
            if original_name == "filterexternal_id":
                return "filter%5BexternalId%5D"
            if original_name == "filterexternal_system":
                return "filter%5BexternalSystem%5D"
            if original_name == "filterid":
                return "filter%5Bid%5D"
            if original_name == "filterlast_modified_since":
                return "filter%5BlastModifiedSince%5D"
            if original_name == "filterroot_id":
                return "filter%5BrootId%5D"
            if original_name == "include":
                return "include"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Returns only items that are identified by the specified codes (separated by commas). For example, ``filter[code]=``2703,2704````.Note that even single codes in number format must be enclosed in double quotes:``filter[code]=``1```` or ``filter[code]=``122. 221````.
        filtercode: Optional[list[str]] = None

        # The ID of the item in the external ERP system. Use this ID to track or look up data in an integrated ERP system. For example, ``filter[externalId]=id1,id2``.
        filterexternal_id: Optional[list[str]] = None

        # The name of the external ERP system. Use this name to identify or search within the integrated system. For example, ``filter[externalSystem]=Sage300``.Max length: 255
        filterexternal_system: Optional[str] = None

        # Returns only the items that are identified by the provided list of item IDs. Separate multiple IDs with commas. For example, ``filter[id]=id1,id2``.
        filterid: Optional[list[str]] = None

        # Returns only items that were modified since the specified date and time, in ISO 8601 format. For example, ``filter[lastModifiedSince]=2020-03-01T13:00:00Z``.
        filterlast_modified_since: Optional[str] = None

        # Query related sub-items for the given root item ID. Separate multiple IDs with commas. For example, ``filter[rootId]=id1,id2``.
        filterroot_id: Optional[list[str]] = None

        # A list of nested resources top include in the response. For example, ``include=subitems`` will return the sub budget items. ``include=attributes`` will return custom attributes which represents the ``properties`` in the response. If ``idOnly`` is set, the response will only include a list of ids, and other include will be ignored. Possible values: ``subitems``, ``attributes``, ``contract``, ``mainContract``, ``mainContractItem``, ``segments``, ``idOnly``, ``compounded``.
        include: Optional[list[str]] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # The number of records to skip before returning results. Used together with ``limit`` to paginate through results, where ``offset`` specifies the starting point and ``limit`` specifies the number of records to return.
        offset: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class BudgetsRequestBuilderGetRequestConfiguration(RequestConfiguration[BudgetsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class BudgetsRequestBuilderPostQueryParameters():
        """
        Creates a budget in the specified project.
        """
        # ``true``: This request forces an override of locked budgeting so the request can succeed. The ability to create, update, or delete budgets can be locked at the project level, and ``force`` enables administrators to override the lock. A locked budget. Only a project administrator is allowed to update, create, or delete budgets when locked.``false``: This request does not override locked budgeting.
        force: Optional[bool] = None

    
    @dataclass
    class BudgetsRequestBuilderPostRequestConfiguration(RequestConfiguration[BudgetsRequestBuilderPostQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

