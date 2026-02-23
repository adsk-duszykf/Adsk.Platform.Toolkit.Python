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
from uuid import UUID
from warnings import warn

if TYPE_CHECKING:
    from .item.time_sheets_item_request_builder import TimeSheetsItemRequestBuilder
    from .time_sheets_get_response import TimeSheetsGetResponse
    from .time_sheets_post_request_body import TimeSheetsPostRequestBody
    from .time_sheets_post_response import TimeSheetsPostResponse

class TimeSheetsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/time-sheets
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new TimeSheetsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/time-sheets{?filter%5BbudgetCode%5D*,filter%5BendDate%5D*,filter%5BlastModifiedSince%5D*,filter%5BstartDate%5D*,filter%5BtrackingItemInstanceId%5D*,include*,limit*,offset*,sort*}", path_parameters)
    
    def by_id(self,id: str) -> TimeSheetsItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.cost.v1.containers.item.timeSheets.item collection
        param id: The timesheet ID. To find the timesheet ID, call `GET time-sheets </en/docs/bim360/v1/reference/http/cost-time-sheets-GET/>`_ and inspect ``results.id`` in the response.
        Returns: TimeSheetsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.time_sheets_item_request_builder import TimeSheetsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return TimeSheetsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[TimeSheetsRequestBuilderGetQueryParameters]] = None) -> Optional[TimeSheetsGetResponse]:
        """
        Retrieves one or more timesheets in the given project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[TimeSheetsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .time_sheets_get_response import TimeSheetsGetResponse

        return await self.request_adapter.send_async(request_info, TimeSheetsGetResponse, None)
    
    async def post(self,body: TimeSheetsPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[TimeSheetsPostResponse]:
        """
        Creates a timesheet for the specified tracking item instance in the given project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[TimeSheetsPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .time_sheets_post_response import TimeSheetsPostResponse

        return await self.request_adapter.send_async(request_info, TimeSheetsPostResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[TimeSheetsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves one or more timesheets in the given project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: TimeSheetsPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates a timesheet for the specified tracking item instance in the given project.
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
    
    def with_url(self,raw_url: str) -> TimeSheetsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: TimeSheetsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return TimeSheetsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class TimeSheetsRequestBuilderGetQueryParameters():
        """
        Retrieves one or more timesheets in the given project.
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
            if original_name == "filterend_date":
                return "filter%5BendDate%5D"
            if original_name == "filterlast_modified_since":
                return "filter%5BlastModifiedSince%5D"
            if original_name == "filterstart_date":
                return "filter%5BstartDate%5D"
            if original_name == "filtertracking_item_instance_id":
                return "filter%5BtrackingItemInstanceId%5D"
            if original_name == "include":
                return "include"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Filter data that belong to associated budget code. For example, ``filter[budgetCode]=code``.To find budget codes, call `GET budgets </en/docs/bim360/v1/reference/http/cost-budgets-GET/>`_ and inspect ``results.code`` in the response.
        filterbudget_code: Optional[str] = None

        # Filter data by its end date. This may be an ISO 8601 string or a range. Ranges can be **lowerValue..upperValue**, **lowerValue..** or **..upperValue**. The range tests are always inclusive of their endpoints.
        filterend_date: Optional[str] = None

        # Returns only items that were modified since the specified date and time, in ISO 8601 format. For example, ``filter[lastModifiedSince]=2020-03-01T13:00:00Z``.
        filterlast_modified_since: Optional[str] = None

        # Filter data by its start date. This may be an ISO 8601 string or a range. Ranges can be **lowerValue..upperValue**, **lowerValue..** or **..upperValue**. The range tests are always inclusive of their endpoints.
        filterstart_date: Optional[str] = None

        # Filter data that belong to associated tracking item instance id. For example, ``filter[trackingItemInstanceId]=id``.
        filtertracking_item_instance_id: Optional[UUID] = None

        # Include additional resources in the response. For example, ``include=meta`` will return the meta data. Possible values: ``meta``.
        include: Optional[list[str]] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # The number of records to skip before returning results. Used together with ``limit`` to paginate through results, where ``offset`` specifies the starting point and ``limit`` specifies the number of records to return.
        offset: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class TimeSheetsRequestBuilderGetRequestConfiguration(RequestConfiguration[TimeSheetsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class TimeSheetsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

