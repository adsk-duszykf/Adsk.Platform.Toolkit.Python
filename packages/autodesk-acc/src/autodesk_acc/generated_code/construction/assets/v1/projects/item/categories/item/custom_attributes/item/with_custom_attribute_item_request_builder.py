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
    from .with_custom_attribute_put_response import WithCustomAttributePutResponse

class WithCustomAttributeItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/assets/v1/projects/{projectId}/categories/{categoryId}/custom-attributes/{customAttributeId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCustomAttributeItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/assets/v1/projects/{projectId}/categories/{categoryId}/custom-attributes/{customAttributeId}{?includeInherited*}", path_parameters)
    
    async def put(self,request_configuration: Optional[RequestConfiguration[WithCustomAttributeItemRequestBuilderPutQueryParameters]] = None) -> Optional[WithCustomAttributePutResponse]:
        """
        PUT categories/:categoryId/custom-attributes/:customAttributeId
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WithCustomAttributePutResponse]
        """
        request_info = self.to_put_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .with_custom_attribute_put_response import WithCustomAttributePutResponse

        return await self.request_adapter.send_async(request_info, WithCustomAttributePutResponse, None)
    
    def to_put_request_information(self,request_configuration: Optional[RequestConfiguration[WithCustomAttributeItemRequestBuilderPutQueryParameters]] = None) -> RequestInformation:
        """
        PUT categories/:categoryId/custom-attributes/:customAttributeId
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.PUT, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithCustomAttributeItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithCustomAttributeItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithCustomAttributeItemRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class WithCustomAttributeItemRequestBuilderPutQueryParameters():
        """
        PUT categories/:categoryId/custom-attributes/:customAttributeId
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "include_inherited":
                return "includeInherited"
            return original_name
        
        # Specifies whether or not to return custom attributes that were inherited from the specified category'sparent category. If ``true``, then it returns inherited custom attributes. If ``false``, then it returns only customattributes explicitly assigned to the specified category. Default is ``false``.
        include_inherited: Optional[bool] = None

    
    @dataclass
    class WithCustomAttributeItemRequestBuilderPutRequestConfiguration(RequestConfiguration[WithCustomAttributeItemRequestBuilderPutQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

