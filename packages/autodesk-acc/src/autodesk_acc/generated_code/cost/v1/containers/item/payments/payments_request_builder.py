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
    from .get_filter_association_type_query_parameter_type import GetFilterAssociationTypeQueryParameterType
    from .item.payments_item_request_builder import PaymentsItemRequestBuilder
    from .payments_get_response import PaymentsGetResponse

class PaymentsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /cost/v1/containers/{containerId}/payments
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new PaymentsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/cost/v1/containers/{containerId}/payments{?filter%5BassociationId%5D*,filter%5BassociationType%5D*,filter%5BbudgetPaymentId%5D*,filter%5BexternalId%5D*,filter%5BexternalSystem%5D*,filter%5Bid%5D*,filter%5BlastModifiedSince%5D*,filter%5Bnumber%5D*,filter%5Bstatus%5D*,include*,limit*,offset*,sort*}", path_parameters)
    
    def by_id(self,id: str) -> PaymentsItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.cost.v1.containers.item.payments.item collection
        param id: The unique ID of the payment to retrieve.
        Returns: PaymentsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.payments_item_request_builder import PaymentsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return PaymentsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[PaymentsRequestBuilderGetQueryParameters]] = None) -> Optional[PaymentsGetResponse]:
        """
        Retrieves payments in the given project based on the specified query criteria.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[PaymentsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .payments_get_response import PaymentsGetResponse

        return await self.request_adapter.send_async(request_info, PaymentsGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[PaymentsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves payments in the given project based on the specified query criteria.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> PaymentsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: PaymentsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return PaymentsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class PaymentsRequestBuilderGetQueryParameters():
        """
        Retrieves payments in the given project based on the specified query criteria.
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
            if original_name == "filterbudget_payment_id":
                return "filter%5BbudgetPaymentId%5D"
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
            if original_name == "filterstatus":
                return "filter%5Bstatus%5D"
            if original_name == "include":
                return "include"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Returns only the payments that are associated with the provided list of contract or main contract IDs. Separate multiple IDs with commas. For example, ``filter[associationId]=id1,id2``.
        filterassociation_id: Optional[list[str]] = None

        # Returns only the payments that are associated with the type of contract specified. Possible values:``Contract`` for cost payments; ``MainContract`` for budget payments. For example, ``filter[associationType]=Contract``.
        filterassociation_type: Optional[GetFilterAssociationTypeQueryParameterType] = None

        # Returns only the payments associated with the budget payments (used to query the related cost payments or expenses) that are identified on this list of IDs. Separate multiple IDs with commas; for example, ``filter[budgetPaymentId]=id1,id2``.
        filterbudget_payment_id: Optional[list[str]] = None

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

        # Returns only payments that have a status on the provided list of statuses. Separate multiple values with commas. For example, ``filter[status]=draft,submitted``. Possible values:``draft``, ``pendingInput``, ``submitted``, ``revise``, ``inReview``, ``accepted``, ``paid``.
        filterstatus: Optional[list[str]] = None

        # Include nested resources in the response. For example, ``include=paymentReferences`` will return payment references to each payment. ``include=attributes`` will return custom attributes which represents the ``properties`` in the response. Possible values: ``paymentReferences``, ``attributes``, ``summaryCalculatedFields``, ``complianceExpiration``.
        include: Optional[list[str]] = None

        # The maximum number of records returned per page. Default: ``100``. A page may contain fewer records than the limit if there are fewer matching items or if it is the last page of results.
        limit: Optional[int] = None

        # The number of records to skip before returning results. Used together with ``limit`` to paginate through results, where ``offset`` specifies the starting point and ``limit`` specifies the number of records to return.
        offset: Optional[int] = None

        # Defines the sort order for the results. Each attribute can be sorted in ``asc`` (default) or ``desc`` order. For example, ``sort=name desc`` sorts the results by name in descending order.
        sort: Optional[str] = None

    
    @dataclass
    class PaymentsRequestBuilderGetRequestConfiguration(RequestConfiguration[PaymentsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

