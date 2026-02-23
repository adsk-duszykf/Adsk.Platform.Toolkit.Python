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
    from .get_sort_query_parameter_type import GetSortQueryParameterType
    from .resources_get_response import ResourcesGetResponse

class ResourcesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/packages/v1/projects/{projectId}/packages/{packageId}/resources
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ResourcesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/packages/v1/projects/{projectId}/packages/{packageId}/resources{?filter%5BfileType%5D*,filter%5Bversion%5D*,limit*,offset*,sort*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ResourcesRequestBuilderGetQueryParameters]] = None) -> Optional[ResourcesGetResponse]:
        """
        Retrieves a list of file versions (“resources”) within a specified package.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ResourcesGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .resources_get_response import ResourcesGetResponse

        return await self.request_adapter.send_async(request_info, ResourcesGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ResourcesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves a list of file versions (“resources”) within a specified package.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> ResourcesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ResourcesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ResourcesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ResourcesRequestBuilderGetQueryParameters():
        """
        Retrieves a list of file versions (“resources”) within a specified package.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "filterfile_type":
                return "filter%5BfileType%5D"
            if original_name == "filterversion":
                return "filter%5Bversion%5D"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Filter by file type. This can be a single value or a comma-separated list of values.For example: ``filter[fileType]=pdf,rvt``. Refer to `Supported Files <https://help.autodesk.com/view/BUILD/ENU/?guid=Supported_Files_Docs>`_ for more details.
        filterfile_type: Optional[str] = None

        # Filter by file version number. This can be a single value or a comma-separated list of values.For example: ``filter[version]=1,2,3``
        filterversion: Optional[str] = None

        # The number of resources to return in the response payload.Possible values: ``1-1000``. Default: ``200``. For example: ``limit=2``.
        limit: Optional[int] = None

        # The number of resources that you want to begin retrieving results from.Default: ``0``. For example: ``offset=10``.
        offset: Optional[int] = None

        # Provide options to sort on single field, in ascending (``asc``) by default or descending (``desc``) order.Possible values of sorting field: ``name``, ``description``, ``updatedAt``, ``approvalStatus``, ``version``. For example: ``sort=name desc``.
        sort: Optional[GetSortQueryParameterType] = None

    
    @dataclass
    class ResourcesRequestBuilderGetRequestConfiguration(RequestConfiguration[ResourcesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

