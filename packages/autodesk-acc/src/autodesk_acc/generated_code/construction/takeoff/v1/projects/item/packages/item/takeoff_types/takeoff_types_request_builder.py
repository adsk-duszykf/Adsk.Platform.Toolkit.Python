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
    from .item.with_takeoff_type_item_request_builder import WithTakeoffTypeItemRequestBuilder
    from .takeoff_types_get_response import TakeoffTypesGetResponse

class TakeoffTypesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/takeoff/v1/projects/{projectId}/packages/{packageId}/takeoff-types
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new TakeoffTypesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/takeoff/v1/projects/{projectId}/packages/{packageId}/takeoff-types{?limit*,offset*}", path_parameters)
    
    def by_takeoff_type_id(self,takeoff_type_id: UUID) -> WithTakeoffTypeItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.takeoff.v1.projects.item.packages.item.takeoffTypes.item collection
        param takeoff_type_id: The takeoff type ID.To find the ID, call `GET takeoff-types </en/docs/acc/v1/reference/http/takeoff-projects-project_id-packages-package_id-takeoff-types-GET/>`_.
        Returns: WithTakeoffTypeItemRequestBuilder
        """
        if takeoff_type_id is None:
            raise TypeError("takeoff_type_id cannot be null.")
        from .item.with_takeoff_type_item_request_builder import WithTakeoffTypeItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["takeoffTypeId"] = takeoff_type_id
        return WithTakeoffTypeItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[TakeoffTypesRequestBuilderGetQueryParameters]] = None) -> Optional[TakeoffTypesGetResponse]:
        """
        Retrieves the takeoff types for a package.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[TakeoffTypesGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .takeoff_types_get_response import TakeoffTypesGetResponse

        return await self.request_adapter.send_async(request_info, TakeoffTypesGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[TakeoffTypesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves the takeoff types for a package.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> TakeoffTypesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: TakeoffTypesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return TakeoffTypesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class TakeoffTypesRequestBuilderGetQueryParameters():
        """
        Retrieves the takeoff types for a package.
        """
        # The maximum number of takeoff types per page.Accepatble values: ``1-10000``.Default value: ``1000``.
        limit: Optional[int] = None

        # The takeoff type index from which the pagination starts. This is zero-based.
        offset: Optional[int] = None

    
    @dataclass
    class TakeoffTypesRequestBuilderGetRequestConfiguration(RequestConfiguration[TakeoffTypesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

