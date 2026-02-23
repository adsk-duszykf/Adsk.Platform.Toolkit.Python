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
    from .custom_identifier.custom_identifier_request_builder import CustomIdentifierRequestBuilder
    from .item.with_rfi_item_request_builder import WithRfiItemRequestBuilder
    from .rfis_post_request_body import RfisPostRequestBody
    from .rfis_post_response import RfisPostResponse

class RfisRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/rfis/v3/projects/{projectId}/rfis
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new RfisRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/rfis/v3/projects/{projectId}/rfis", path_parameters)
    
    def by_rfi_id(self,rfi_id: str) -> WithRfiItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.rfis.v3.projects.item.rfis.item collection
        param rfi_id: The ID of the RFI. To find the ID, call `POST search:rfis </en/docs/acc/v1/reference/http/rfis-rfi-search-POST/>`_.
        Returns: WithRfiItemRequestBuilder
        """
        if rfi_id is None:
            raise TypeError("rfi_id cannot be null.")
        from .item.with_rfi_item_request_builder import WithRfiItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["rfiId"] = rfi_id
        return WithRfiItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,body: RfisPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[RfisPostResponse]:
        """
        Adds an RFI (request for information) to a project.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[RfisPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .rfis_post_response import RfisPostResponse

        return await self.request_adapter.send_async(request_info, RfisPostResponse, None)
    
    def to_post_request_information(self,body: RfisPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Adds an RFI (request for information) to a project.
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
    
    def with_url(self,raw_url: str) -> RfisRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: RfisRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return RfisRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def custom_identifier(self) -> CustomIdentifierRequestBuilder:
        """
        The customIdentifier property
        """
        from .custom_identifier.custom_identifier_request_builder import CustomIdentifierRequestBuilder

        return CustomIdentifierRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class RfisRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

