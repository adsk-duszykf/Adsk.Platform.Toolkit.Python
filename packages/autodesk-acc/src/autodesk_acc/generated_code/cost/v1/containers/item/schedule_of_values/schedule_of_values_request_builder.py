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
    from .item.schedule_of_values_item_request_builder import ScheduleOfValuesItemRequestBuilder
    from .schedule_of_values_get_response import ScheduleOfValuesGetResponse
    from .schedule_of_values_post_request_body import ScheduleOfValuesPostRequestBody
    from .schedule_of_values_post_response import ScheduleOfValuesPostResponse

class ScheduleOfValuesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/schedule-of-values
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ScheduleOfValuesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/schedule-of-values{?filter%5BbudgetId%5D*,filter%5BcontractId%5D*,filter%5BexternalId%5D*,filter%5BexternalSystem%5D*,filter%5Bid%5D*,filter%5BincludeChangeOrders%5D*,include*,limit*,offset*,sort*}", path_parameters)
    
    def by_id(self,id: str) -> ScheduleOfValuesItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.cost.v1.containers.item.scheduleOfValues.item collection
        param id: The unique ID of this SOV item.
        Returns: ScheduleOfValuesItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.schedule_of_values_item_request_builder import ScheduleOfValuesItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return ScheduleOfValuesItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ScheduleOfValuesRequestBuilderGetQueryParameters]] = None) -> Optional[ScheduleOfValuesGetResponse]:
        """
        Retrieves one or more schedule of values (SOV) items in the given project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ScheduleOfValuesGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .schedule_of_values_get_response import ScheduleOfValuesGetResponse

        return await self.request_adapter.send_async(request_info, ScheduleOfValuesGetResponse, None)
    
    async def post(self,body: ScheduleOfValuesPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[ScheduleOfValuesPostResponse]:
        """
        Creates a new schedule of values (SOV) item for the given project as a child of an existing SOV item.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ScheduleOfValuesPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .schedule_of_values_post_response import ScheduleOfValuesPostResponse

        return await self.request_adapter.send_async(request_info, ScheduleOfValuesPostResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ScheduleOfValuesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves one or more schedule of values (SOV) items in the given project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: ScheduleOfValuesPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates a new schedule of values (SOV) item for the given project as a child of an existing SOV item.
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
    
    def with_url(self,raw_url: str) -> ScheduleOfValuesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ScheduleOfValuesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ScheduleOfValuesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ScheduleOfValuesRequestBuilderGetQueryParameters():
        """
        Retrieves one or more schedule of values (SOV) items in the given project.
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
            if original_name == "filtercontract_id":
                return "filter%5BcontractId%5D"
            if original_name == "filterexternal_id":
                return "filter%5BexternalId%5D"
            if original_name == "filterexternal_system":
                return "filter%5BexternalSystem%5D"
            if original_name == "filterid":
                return "filter%5Bid%5D"
            if original_name == "filterinclude_change_orders":
                return "filter%5BincludeChangeOrders%5D"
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

        # Returns only items associated with the contracts identified on this list of IDs. Separate multiple IDs with commas; for example:``filter[contractId]=id1,id2``.You can also provide a value of ``blank`` to return items that are not linked to any contract; for example:``filter[contractId]=blank``.
        filtercontract_id: Optional[list[str]] = None

        # The ID of the item in the external ERP system. Use this ID to track or look up data in an integrated ERP system. For example, ``filter[externalId]=id1,id2``.
        filterexternal_id: Optional[list[str]] = None

        # The name of the external ERP system. Use this name to identify or search within the integrated system. For example, ``filter[externalSystem]=Sage300``.Max length: 255
        filterexternal_system: Optional[str] = None

        # Returns only the items that are identified by the provided list of item IDs. Separate multiple IDs with commas. For example, ``filter[id]=id1,id2``.
        filterid: Optional[list[str]] = None

        # ``false``: (default) will Returns only original contracted SOV items.``true``:  will include items from approved change orders.
        filterinclude_change_orders: Optional[bool] = None

        # Return the specified nested resources in the response. For example, ``include=subitems`` returns the project's SOV items. Note that for a value of ``idOnly``, the response includes only a list of SOV item IDs, and other ``include`` values are ignored. Possible values: ``subitems``, ``attributes``, ``idOnly``.
        include: Optional[list[str]] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # The number of records to skip before returning results. Used together with ``limit`` to paginate through results, where ``offset`` specifies the starting point and ``limit`` specifies the number of records to return.
        offset: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class ScheduleOfValuesRequestBuilderGetRequestConfiguration(RequestConfiguration[ScheduleOfValuesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class ScheduleOfValuesRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

