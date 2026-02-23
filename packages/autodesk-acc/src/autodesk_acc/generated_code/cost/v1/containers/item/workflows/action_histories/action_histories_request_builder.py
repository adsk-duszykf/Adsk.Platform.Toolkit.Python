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
    from .action_histories_get_response import ActionHistoriesGetResponse
    from .get_association_type_query_parameter_type import GetAssociationTypeQueryParameterType

class ActionHistoriesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/workflows/action-histories
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ActionHistoriesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/workflows/action-histories?associationId={associationId}&associationType={associationType}{&cursorState*,filter%5Btype%5D*,limit*,sort*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ActionHistoriesRequestBuilderGetQueryParameters]] = None) -> Optional[ActionHistoriesGetResponse]:
        """
        Retrieves workflow action histories for the specified container. This endpoint is compatible with both BIM 360 and Autodesk Construction Cloud (ACC) projects.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ActionHistoriesGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .action_histories_get_response import ActionHistoriesGetResponse

        return await self.request_adapter.send_async(request_info, ActionHistoriesGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ActionHistoriesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves workflow action histories for the specified container. This endpoint is compatible with both BIM 360 and Autodesk Construction Cloud (ACC) projects.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> ActionHistoriesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ActionHistoriesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ActionHistoriesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ActionHistoriesRequestBuilderGetQueryParameters():
        """
        Retrieves workflow action histories for the specified container. This endpoint is compatible with both BIM 360 and Autodesk Construction Cloud (ACC) projects.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "association_id":
                return "associationId"
            if original_name == "association_type":
                return "associationType"
            if original_name == "cursor_state":
                return "cursorState"
            if original_name == "filtertype":
                return "filter%5Btype%5D"
            if original_name == "limit":
                return "limit"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # The object ID of the item is associated to. For example, ID of the budget, contract or cost item. Use comma separated string for multiple IDs.
        association_id: Optional[list[str]] = None

        # The type of the item is associated to. Possible values ``Contract``, ``Payment``, ``BudgetPayment``, ``CostPayment``, ``Expense``, ``PCO``, ``OCO``, ``SCO``, ``RCO``, ``RFQ``, ``DistributionItem``.
        association_type: Optional[GetAssociationTypeQueryParameterType] = None

        # A cursor token used for paginating results.This value is returned in the response when additional pages of data are available. Pass the returned `cursorState` into a subsequent request to retrieve the next page of results.The cursor token is an opaque string. Do not modify or parse its contents.
        cursor_state: Optional[str] = None

        # Filters the results by action history type.Possible values:``Approval`` – actions related to approval workflows (e.g., approve, reject).``Normal`` – other types of non-approval actions (e.g., created, updated).If not specified, both types are included.Values are case-sensitive.
        filtertype: Optional[str] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class ActionHistoriesRequestBuilderGetRequestConfiguration(RequestConfiguration[ActionHistoriesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

