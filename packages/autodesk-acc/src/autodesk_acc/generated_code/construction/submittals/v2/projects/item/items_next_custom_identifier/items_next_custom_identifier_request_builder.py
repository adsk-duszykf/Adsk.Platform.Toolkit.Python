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
    from .items_next_custom_identifier_get_response import ItemsNextCustomIdentifierGetResponse

class ItemsNextCustomIdentifierRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/submittals/v2/projects/{projectId}/items:next-custom-identifier
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ItemsNextCustomIdentifierRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/submittals/v2/projects/{projectId}/items:next-custom-identifier{?specId*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ItemsNextCustomIdentifierRequestBuilderGetQueryParameters]] = None) -> Optional[ItemsNextCustomIdentifierGetResponse]:
        """
        Retrieves the next available custom identifier for a submittal item in a project. The identifier is generated based on specific rules:
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ItemsNextCustomIdentifierGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .items_next_custom_identifier_get_response import ItemsNextCustomIdentifierGetResponse

        return await self.request_adapter.send_async(request_info, ItemsNextCustomIdentifierGetResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ItemsNextCustomIdentifierRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves the next available custom identifier for a submittal item in a project. The identifier is generated based on specific rules:
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> ItemsNextCustomIdentifierRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ItemsNextCustomIdentifierRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ItemsNextCustomIdentifierRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ItemsNextCustomIdentifierRequestBuilderGetQueryParameters():
        """
        Retrieves the next available custom identifier for a submittal item in a project. The identifier is generated based on specific rules:
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "spec_id":
                return "specId"
            return original_name
        
        # The item spec ID. This parameter is only required when the project is in spec sequence type (as opposed to global sequence).To verify the sequence type, call `GET metadata </en/docs/acc/v1/reference/http/submittals-metadata-GET/>`_, and check ``customIdentifierSequenceType``.To get the spec ID, call `GET specs </en/docs/acc/v1/reference/http/submittals-specs-GET/>`_, and select the relevant ID (``id``).
        spec_id: Optional[UUID] = None

    
    @dataclass
    class ItemsNextCustomIdentifierRequestBuilderGetRequestConfiguration(RequestConfiguration[ItemsNextCustomIdentifierRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

