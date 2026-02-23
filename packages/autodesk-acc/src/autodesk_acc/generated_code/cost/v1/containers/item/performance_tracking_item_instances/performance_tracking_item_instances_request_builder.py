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
    from .item.performance_tracking_item_instances_item_request_builder import PerformanceTrackingItemInstancesItemRequestBuilder
    from .performance_tracking_item_instances_get_response import PerformanceTrackingItemInstancesGetResponse
    from .performance_tracking_item_instances_post_request_body import PerformanceTrackingItemInstancesPostRequestBody
    from .performance_tracking_item_instances_post_response import PerformanceTrackingItemInstancesPostResponse

class PerformanceTrackingItemInstancesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/performance-tracking-item-instances
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new PerformanceTrackingItemInstancesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/performance-tracking-item-instances{?filter%5BbudgetCode%5D*,filter%5BbudgetId%5D*,filter%5Bid%5D*,filter%5BlastModifiedSince%5D*,filter%5Bname%5D*,filter%5Bnumber%5D*,limit*,offset*,sort*}", path_parameters)
    
    def by_id(self,id: str) -> PerformanceTrackingItemInstancesItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.cost.v1.containers.item.performanceTrackingItemInstances.item collection
        param id: The tracking item instance ID. To find the instance ID, call `GET performance-tracking-item-instances </en/docs/bim360/v1/reference/http/cost-performance-tracking-item-instances-GET/>`_ and inspect ``results.id`` in the response.
        Returns: PerformanceTrackingItemInstancesItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.performance_tracking_item_instances_item_request_builder import PerformanceTrackingItemInstancesItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return PerformanceTrackingItemInstancesItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[PerformanceTrackingItemInstancesRequestBuilderGetQueryParameters]] = None) -> Optional[PerformanceTrackingItemInstancesGetResponse]:
        """
        Retrieves performance tracking item instances for the specified container. This endpoint is compatible with both BIM 360 and Autodesk Construction Cloud (ACC) projects.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[PerformanceTrackingItemInstancesGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .performance_tracking_item_instances_get_response import PerformanceTrackingItemInstancesGetResponse

        return await self.request_adapter.send_async(request_info, PerformanceTrackingItemInstancesGetResponse, None)
    
    async def post(self,body: PerformanceTrackingItemInstancesPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[PerformanceTrackingItemInstancesPostResponse]:
        """
        Note that a default tracking item instance is automatically generated when a tracking item is created, so use this endpoint only to create additional tracking item instances.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[PerformanceTrackingItemInstancesPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .performance_tracking_item_instances_post_response import PerformanceTrackingItemInstancesPostResponse

        return await self.request_adapter.send_async(request_info, PerformanceTrackingItemInstancesPostResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[PerformanceTrackingItemInstancesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves performance tracking item instances for the specified container. This endpoint is compatible with both BIM 360 and Autodesk Construction Cloud (ACC) projects.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: PerformanceTrackingItemInstancesPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Note that a default tracking item instance is automatically generated when a tracking item is created, so use this endpoint only to create additional tracking item instances.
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
    
    def with_url(self,raw_url: str) -> PerformanceTrackingItemInstancesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: PerformanceTrackingItemInstancesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return PerformanceTrackingItemInstancesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class PerformanceTrackingItemInstancesRequestBuilderGetQueryParameters():
        """
        Retrieves performance tracking item instances for the specified container. This endpoint is compatible with both BIM 360 and Autodesk Construction Cloud (ACC) projects.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "filterbudget_code":
                return "filter%5BbudgetCode%5D"
            if original_name == "filterbudget_id":
                return "filter%5BbudgetId%5D"
            if original_name == "filterid":
                return "filter%5Bid%5D"
            if original_name == "filterlast_modified_since":
                return "filter%5BlastModifiedSince%5D"
            if original_name == "filtername":
                return "filter%5Bname%5D"
            if original_name == "filternumber":
                return "filter%5Bnumber%5D"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Filter data that belong to associated budget code. For example, ``filter[budgetCode]=code1,code2``.
        filterbudget_code: Optional[list[str]] = None

        # Returns only tracking item instances that belong to the budgets identified by the provided list of budget IDs (separated with commas). For example, ``filter[budgetId]=id1,id2``. Note that you can return the instances that are not linked to any budget using ``filter[budgetId]=blank``. To find budget IDs, call `GET budgets </en/docs/bim360/v1/reference/http/cost-budgets-GET/>`_ and inspect ``results.id`` in the response.
        filterbudget_id: Optional[list[str]] = None

        # Returns only the items that are identified by the provided list of item IDs. Separate multiple IDs with commas. For example, ``filter[id]=id1,id2``.
        filterid: Optional[list[str]] = None

        # Returns only items that were modified since the specified date and time, in ISO 8601 format. For example, ``filter[lastModifiedSince]=2020-03-01T13:00:00Z``.
        filterlast_modified_since: Optional[str] = None

        # The item's name. For example, ``filter[name]=Labor,Material``.
        filtername: Optional[list[str]] = None

        # Returns only the items that are identified by the provided list of auto-generated sequence numbers. Separate multiple numbers with commas; for example, ``filter[number]=0001,0002``.
        filternumber: Optional[list[str]] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # The number of records to skip before returning results. Used together with ``limit`` to paginate through results, where ``offset`` specifies the starting point and ``limit`` specifies the number of records to return.
        offset: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class PerformanceTrackingItemInstancesRequestBuilderGetRequestConfiguration(RequestConfiguration[PerformanceTrackingItemInstancesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class PerformanceTrackingItemInstancesRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

