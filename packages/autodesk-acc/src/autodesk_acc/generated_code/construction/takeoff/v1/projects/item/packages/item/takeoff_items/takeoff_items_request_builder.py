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
    from .item.with_takeoff_item_item_request_builder import WithTakeoffItemItemRequestBuilder
    from .takeoff_items_get_response import TakeoffItemsGetResponse

class TakeoffItemsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/takeoff/v1/projects/{projectId}/packages/{packageId}/takeoff-items
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new TakeoffItemsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/takeoff/v1/projects/{projectId}/packages/{packageId}/takeoff-items{?limit*,offset*}", path_parameters)
    
    def by_takeoff_item_id(self,takeoff_item_id: UUID) -> WithTakeoffItemItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.takeoff.v1.projects.item.packages.item.takeoffItems.item collection
        param takeoff_item_id: The takeoff item ID.To find the ID, call `GET takeoff-items </en/docs/acc/v1/reference/http/takeoff-projects-project_id-packages-package_id-takeoff-items-GET/>`_.
        Returns: WithTakeoffItemItemRequestBuilder
        """
        if takeoff_item_id is None:
            raise TypeError("takeoff_item_id cannot be null.")
        from .item.with_takeoff_item_item_request_builder import WithTakeoffItemItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["takeoffItemId"] = takeoff_item_id
        return WithTakeoffItemItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[TakeoffItemsRequestBuilderGetQueryParameters]] = None) -> Optional[TakeoffItemsGetResponse]:
        """
        Retrieves the takeoff items for a package.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[TakeoffItemsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .takeoff_items_get_response import TakeoffItemsGetResponse

        return await self.request_adapter.send_async(request_info, TakeoffItemsGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[TakeoffItemsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves the takeoff items for a package.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> TakeoffItemsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: TakeoffItemsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return TakeoffItemsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class TakeoffItemsRequestBuilderGetQueryParameters():
        """
        Retrieves the takeoff items for a package.
        """
        # The maximum number of takeoff items per page.Acceptable values: ``1-10000``.Default value: ``1000``.
        limit: Optional[int] = None

        # The takeoff item index from which the pagination starts. This is zero-based.
        offset: Optional[int] = None

    
    @dataclass
    class TakeoffItemsRequestBuilderGetRequestConfiguration(RequestConfiguration[TakeoffItemsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

