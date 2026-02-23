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
    from .get_sort_query_parameter_type import GetSortQueryParameterType
    from .item.with_transmittal_item_request_builder import WithTransmittalItemRequestBuilder
    from .transmittals_get_response import TransmittalsGetResponse

class TransmittalsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/transmittals/v1/projects/{projectId}/transmittals
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new TransmittalsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/transmittals/v1/projects/{projectId}/transmittals{?limit*,offset*,sort*}", path_parameters)
    
    def by_transmittal_id(self,transmittal_id: UUID) -> WithTransmittalItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.transmittals.v1.projects.item.transmittals.item collection
        param transmittal_id: The ID of the transmittal. To find the ID, call `GET transmittals </en/docs/acc/v1/reference/http/transmittals-listtransmittals-GET/>`_.
        Returns: WithTransmittalItemRequestBuilder
        """
        if transmittal_id is None:
            raise TypeError("transmittal_id cannot be null.")
        from .item.with_transmittal_item_request_builder import WithTransmittalItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["transmittalId"] = transmittal_id
        return WithTransmittalItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[TransmittalsRequestBuilderGetQueryParameters]] = None) -> Optional[TransmittalsGetResponse]:
        """
        Retrieves all transmittals created in the specified project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[TransmittalsGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .transmittals_get_response import TransmittalsGetResponse

        return await self.request_adapter.send_async(request_info, TransmittalsGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[TransmittalsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves all transmittals created in the specified project.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> TransmittalsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: TransmittalsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return TransmittalsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class TransmittalsRequestBuilderGetQueryParameters():
        """
        Retrieves all transmittals created in the specified project.
        """
        # The maximum number of results to return per page.Acceptable values: 1-200.Default value: 20.For example, to limit the response to two results per page, use ``limit=2``.
        limit: Optional[int] = None

        # The index from which the response starts returning results.Default value: 0.For example, to skip the first three results, use ``offset=3``.
        offset: Optional[int] = None

        # Sorts the transmittals by a supported field and order.By default, results are sorted by ``sequenceId desc`` (descending order).To sort in ascending order, add ``asc`` after the field name.Format: ``sort=<field> [asc or desc]``Possible values: ``status``, ``sequenceId``, ``title``, ``sentByName``, ``createdAt``, ``documentsCount``.Examples:- ``sort=status asc`` – sorts transmittals by status in ascending order.- ``sort=createdAt desc`` – sorts transmittals by creation date in descending order.
        sort: Optional[GetSortQueryParameterType] = None

    
    @dataclass
    class TransmittalsRequestBuilderGetRequestConfiguration(RequestConfiguration[TransmittalsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

