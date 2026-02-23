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
    from .item.with_value_item_request_builder import WithValueItemRequestBuilder
    from .values_get_response import ValuesGetResponse
    from .values_post_request_body import ValuesPostRequestBody
    from .values_post_response import ValuesPostResponse

class ValuesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/segments/{segmentId}/values
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ValuesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/segments/{segmentId}/values{?filter%5Bcode%5D*,filter%5BlastModifiedSince%5D*,filter%5BoriginalCode%5D*,filter%5BparentId%5D*,limit*,offset*,sort*}", path_parameters)
    
    def by_value_id(self,value_id: str) -> WithValueItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.cost.v1.containers.item.segments.item.values.item collection
        param value_id: The segment value ID. To obtain a segment value ID, use `GET segments/:segmentId/values </en/docs/bim360/v1/reference/http/cost-values-GET/>`_.
        Returns: WithValueItemRequestBuilder
        """
        if value_id is None:
            raise TypeError("value_id cannot be null.")
        from .item.with_value_item_request_builder import WithValueItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["valueId"] = value_id
        return WithValueItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ValuesRequestBuilderGetQueryParameters]] = None) -> Optional[ValuesGetResponse]:
        """
        Retrieves all of the defined segment values for a specific segment.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ValuesGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .values_get_response import ValuesGetResponse

        return await self.request_adapter.send_async(request_info, ValuesGetResponse, None)
    
    async def post(self,body: ValuesPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[ValuesPostResponse]:
        """
        Creates a segment value in a budget code segment.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ValuesPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .values_post_response import ValuesPostResponse

        return await self.request_adapter.send_async(request_info, ValuesPostResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ValuesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves all of the defined segment values for a specific segment.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: ValuesPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates a segment value in a budget code segment.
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
    
    def with_url(self,raw_url: str) -> ValuesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ValuesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ValuesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ValuesRequestBuilderGetQueryParameters():
        """
        Retrieves all of the defined segment values for a specific segment.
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
            if original_name == "filterlast_modified_since":
                return "filter%5BlastModifiedSince%5D"
            if original_name == "filteroriginal_code":
                return "filter%5BoriginalCode%5D"
            if original_name == "filterparent_id":
                return "filter%5BparentId%5D"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Returns only items that are identified by the specified codes (separated by commas). For example, ``filter[code]=``2703,2704````.Note that even single codes in number format must be enclosed in double quotes:``filter[code]=``1```` or ``filter[code]=``122. 221````.
        filtercode: Optional[list[str]] = None

        # Returns only items that were modified since the specified date and time, in ISO 8601 format. For example, ``filter[lastModifiedSince]=2020-03-01T13:00:00Z``.
        filterlast_modified_since: Optional[str] = None

        # Returns only the values of segments with the specified original codes, including delimiters. For example, ``filter[originalCode]=27-03,27-04``.
        filteroriginal_code: Optional[list[str]] = None

        # Returns only the values of segments with the specified IDs of parent segments. Separate multiple parent IDs with commas. For example, ``filter[parentId]=parentId1,parentId2``. You can also return the values of segments that have no parent by including ``filter[parentId]=blank``.
        filterparent_id: Optional[list[str]] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # The number of records to skip before returning results. Used together with ``limit`` to paginate through results, where ``offset`` specifies the starting point and ``limit`` specifies the number of records to return.
        offset: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class ValuesRequestBuilderGetRequestConfiguration(RequestConfiguration[ValuesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class ValuesRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

