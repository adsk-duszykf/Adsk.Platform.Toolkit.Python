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
    from .cost_items_get_response import CostItemsGetResponse
    from .cost_items_post_request_body import CostItemsPostRequestBody
    from .cost_items_post_response import CostItemsPostResponse
    from .item.with_cost_item_item_request_builder import WithCostItemItemRequestBuilder

class CostItemsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/cost-items
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CostItemsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/cost-items{?filter%5BbudgetId%5D*,filter%5BbudgetStatus%5D*,filter%5BchangeOrderId%5D*,filter%5BcontractId%5D*,filter%5BcostStatus%5D*,filter%5BexternalId%5D*,filter%5BexternalSystem%5D*,filter%5Bid%5D*,filter%5BlastModifiedSince%5D*,filter%5Bnumber%5D*,include*,limit*,offset*,sort*}", path_parameters)
    
    def by_cost_item_id(self,cost_item_id: str) -> WithCostItemItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.cost.v1.containers.item.costItems.item collection
        param cost_item_id: The ID of the cost item.
        Returns: WithCostItemItemRequestBuilder
        """
        if cost_item_id is None:
            raise TypeError("cost_item_id cannot be null.")
        from .item.with_cost_item_item_request_builder import WithCostItemItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["costItemId"] = cost_item_id
        return WithCostItemItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[CostItemsRequestBuilderGetQueryParameters]] = None) -> Optional[CostItemsGetResponse]:
        """
        Retrieves a list of all cost items in the specified cost container for a project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CostItemsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .cost_items_get_response import CostItemsGetResponse

        return await self.request_adapter.send_async(request_info, CostItemsGetResponse, None)
    
    async def post(self,body: CostItemsPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CostItemsPostResponse]:
        """
        Creates a new cost item in the specified project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CostItemsPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .cost_items_post_response import CostItemsPostResponse

        return await self.request_adapter.send_async(request_info, CostItemsPostResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[CostItemsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves a list of all cost items in the specified cost container for a project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CostItemsPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates a new cost item in the specified project.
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
    
    def with_url(self,raw_url: str) -> CostItemsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: CostItemsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return CostItemsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class CostItemsRequestBuilderGetQueryParameters():
        """
        Retrieves a list of all cost items in the specified cost container for a project.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "filterbudget_id":
                return "filter%5BbudgetId%5D"
            if original_name == "filterbudget_status":
                return "filter%5BbudgetStatus%5D"
            if original_name == "filterchange_order_id":
                return "filter%5BchangeOrderId%5D"
            if original_name == "filtercontract_id":
                return "filter%5BcontractId%5D"
            if original_name == "filtercost_status":
                return "filter%5BcostStatus%5D"
            if original_name == "filterexternal_id":
                return "filter%5BexternalId%5D"
            if original_name == "filterexternal_system":
                return "filter%5BexternalSystem%5D"
            if original_name == "filterid":
                return "filter%5Bid%5D"
            if original_name == "filterlast_modified_since":
                return "filter%5BlastModifiedSince%5D"
            if original_name == "filternumber":
                return "filter%5Bnumber%5D"
            if original_name == "include":
                return "include"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Returns only tracking item instances that belong to the budgets identified by the provided list of budget IDs (separated with commas). For example, ``filter[budgetId]=id1,id2``. Note that you can return the instances that are not linked to any budget using ``filter[budgetId]=blank``. To find budget IDs, call `GET budgets </en/docs/bim360/v1/reference/http/cost-budgets-GET/>`_ and inspect ``results.id`` in the response.
        filterbudget_id: Optional[list[str]] = None

        # Returns only the items that are linked to budgets that have the specified status codes. Separate multiple codes with commas. For example, ``filter[budgetStatus]=draft,open``.  Possible values ``draft``, ``open``, ``submitted``, ``accepted``, ``approved``, ``executed``, ``rejected``. For more information about cost item budget statuses, see `Cost Item Statuses <https://help.autodesk.com/view/BUILD/ENU/?guid=Cost_Change_Order_Statuses#cost-item-statuses>`_.
        filterbudget_status: Optional[list[str]] = None

        # The change order ID. Separate multiple IDs with commas. For example,``filter[changeOrderId]=id1,id2``.
        filterchange_order_id: Optional[list[str]] = None

        # Returns only items associated with the contracts identified on this list of IDs. Separate multiple IDs with commas; for example:``filter[contractId]=id1,id2``.You can also provide a value of ``blank`` to return items that are not linked to any contract; for example:``filter[contractId]=blank``.
        filtercontract_id: Optional[list[str]] = None

        # Returns only the items that have the specified status codes. Separate multiple codes with commas. For example, ``filter[budgetStatus]=draft,open``.  Possible values ``draft``, ``open``, ``pricing``, ``proposed``, ``accepted``, ``approved``, ``executed``, ``rejected``. For more information about cost item cost statuses, see `Cost Item Statuses <https://help.autodesk.com/view/BUILD/ENU/?guid=Cost_Change_Order_Statuses#cost-item-statuses>`_.
        filtercost_status: Optional[list[str]] = None

        # The ID of the item in the external ERP system. Use this ID to track or look up data in an integrated ERP system. For example, ``filter[externalId]=id1,id2``.
        filterexternal_id: Optional[list[str]] = None

        # The name of the external ERP system. Use this name to identify or search within the integrated system. For example, ``filter[externalSystem]=Sage300``.Max length: 255
        filterexternal_system: Optional[str] = None

        # Returns only the items that are identified by the provided list of item IDs. Separate multiple IDs with commas. For example, ``filter[id]=id1,id2``.
        filterid: Optional[list[str]] = None

        # Returns only items that were modified since the specified date and time, in ISO 8601 format. For example, ``filter[lastModifiedSince]=2020-03-01T13:00:00Z``.
        filterlast_modified_since: Optional[str] = None

        # Returns only the items that are identified by the provided list of auto-generated sequence numbers. Separate multiple numbers with commas; for example, ``filter[number]=0001,0002``.
        filternumber: Optional[list[str]] = None

        # A list of resources related to the returned cost items to include in the response. Resources can have a maximum length of 100. For example, ``include=changeOrders`` returns the change orders that contain each cost item. ``include=attributes`` returns custom attributes, which represent the ``properties`` in the response. Possible values: ``budget``, ``changeOrders``, ``subCostItems``, ``attributes``.
        include: Optional[list[str]] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # The number of records to skip before returning results. Used together with ``limit`` to paginate through results, where ``offset`` specifies the starting point and ``limit`` specifies the number of records to return.
        offset: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class CostItemsRequestBuilderGetRequestConfiguration(RequestConfiguration[CostItemsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class CostItemsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

