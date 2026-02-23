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
    from .payment_items_get_response import PaymentItemsGetResponse

class PaymentItemsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/payment-items
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new PaymentItemsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/payment-items{?filter%5BassociationId%5D*,filter%5BassociationType%5D*,filter%5BpaymentId%5D*,limit*,offset*,sort*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[PaymentItemsRequestBuilderGetQueryParameters]] = None) -> Optional[PaymentItemsGetResponse]:
        """
        Retrieves payment items in the given project based on ``associationId`` and ``paymentId``.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[PaymentItemsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .payment_items_get_response import PaymentItemsGetResponse

        return await self.request_adapter.send_async(request_info, PaymentItemsGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[PaymentItemsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves payment items in the given project based on ``associationId`` and ``paymentId``.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> PaymentItemsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: PaymentItemsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return PaymentItemsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class PaymentItemsRequestBuilderGetQueryParameters():
        """
        Retrieves payment items in the given project based on ``associationId`` and ``paymentId``.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "filterassociation_id":
                return "filter%5BassociationId%5D"
            if original_name == "filterassociation_type":
                return "filter%5BassociationType%5D"
            if original_name == "filterpayment_id":
                return "filter%5BpaymentId%5D"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Return only the payment items that are associated with the provided list of contract or main contract IDs. Separate multiple IDs with commas. For example, ``filter[associationId]=id1,id2``.
        filterassociation_id: Optional[list[str]] = None

        # Return only the payment items that are associated with the type of original entities specified. For example, ``filter[associationType]=SOV,SCO``.Possible values for cost payment: ``SOV,SCO,CostItem,MaterialsOnSite``, and budget payments: ``MainContractItem,OCO,CostItem,SubCostItem,MaterialsOnSite``.
        filterassociation_type: Optional[list[str]] = None

        # Return only the payment items that are associated with the payments identified by the provided list of payment IDs. Separate multiple IDs with commas. For example, ``filter[id]=id1,id2``.
        filterpayment_id: Optional[list[str]] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # The number of records to skip before returning results. Used together with ``limit`` to paginate through results, where ``offset`` specifies the starting point and ``limit`` specifies the number of records to return.
        offset: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class PaymentItemsRequestBuilderGetRequestConfiguration(RequestConfiguration[PaymentItemsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

