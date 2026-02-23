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
    from .custom_attributes_get_response import CustomAttributesGetResponse
    from .custom_attributes_post_request_body import CustomAttributesPostRequestBody
    from .custom_attributes_post_response import CustomAttributesPostResponse
    from .item.with_custom_attribute_item_request_builder import WithCustomAttributeItemRequestBuilder

class CustomAttributesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/assets/v1/projects/{projectId}/custom-attributes
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CustomAttributesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/assets/v1/projects/{projectId}/custom-attributes{?cursorState*,filter%5BupdatedAt%5D*,includeDeleted*,limit*,renameConflicting*}", path_parameters)
    
    def by_custom_attribute_id(self,custom_attribute_id: UUID) -> WithCustomAttributeItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.assets.v1.projects.item.customAttributes.item collection
        param custom_attribute_id: Asset custom attribute ID
        Returns: WithCustomAttributeItemRequestBuilder
        """
        if custom_attribute_id is None:
            raise TypeError("custom_attribute_id cannot be null.")
        from .item.with_custom_attribute_item_request_builder import WithCustomAttributeItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["customAttributeId"] = custom_attribute_id
        return WithCustomAttributeItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[CustomAttributesRequestBuilderGetQueryParameters]] = None) -> Optional[CustomAttributesGetResponse]:
        """
        GET custom-attributes
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CustomAttributesGetResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .custom_attributes_get_response import CustomAttributesGetResponse

        return await self.request_adapter.send_async(request_info, CustomAttributesGetResponse, None)
    
    async def post(self,body: CustomAttributesPostRequestBody, request_configuration: Optional[RequestConfiguration[CustomAttributesRequestBuilderPostQueryParameters]] = None) -> Optional[CustomAttributesPostResponse]:
        """
        POST custom-attributes
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CustomAttributesPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .custom_attributes_post_response import CustomAttributesPostResponse

        return await self.request_adapter.send_async(request_info, CustomAttributesPostResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[CustomAttributesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        GET custom-attributes
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CustomAttributesPostRequestBody, request_configuration: Optional[RequestConfiguration[CustomAttributesRequestBuilderPostQueryParameters]] = None) -> RequestInformation:
        """
        POST custom-attributes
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
    
    def with_url(self,raw_url: str) -> CustomAttributesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: CustomAttributesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return CustomAttributesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class CustomAttributesRequestBuilderGetQueryParameters():
        """
        GET custom-attributes
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "cursor_state":
                return "cursorState"
            if original_name == "filterupdated_at":
                return "filter%5BupdatedAt%5D"
            if original_name == "include_deleted":
                return "includeDeleted"
            if original_name == "limit":
                return "limit"
            return original_name
        
        # An opaque cursor token that identifies where the next page of paginated results should start. It's returned ineach paginated response so that it can be supplied in the next request to continue paginated results. If apaginated response contains no ``cursorState`` value, then there are no further pages to return.Omit this field to initiate a paginated request or to restart pagination.
        cursor_state: Optional[str] = None

        # A string that specifies a date and time or a date and time range at which all returned objects mast have beenupdated. A single date and time takes this format: ``YYYY-MM-DDThh:mm:ss.SSSZ``, A date and time range takes thisformat: ``YYYY-MM-DDThh:mm:ss.SSSZ..YYYY-MM-DDThh:mm:ss.SSSZ``. Range queries can be closed or open in eitherdirection: ``YYYY-MM-DDThh:mm:ss.SSSZ..`` or ``..YYYY-MM-DDThh:mm:ss.SSSZ``.
        filterupdated_at: Optional[str] = None

        # Whether or not soft-deleted object should be included in the response. If ``true``, soft-deleted objects are returned. If ``false``, they are not. The default is ``false``.
        include_deleted: Optional[bool] = None

        # The maximum number of objects that can be returned in a page. A request might return fewer objects than the limit if the Assets service runs out of specified objects to return - at the end of a set of paged results, for example. The maximum limit is ``200``; the default limit is ``25``.
        limit: Optional[int] = None

    
    @dataclass
    class CustomAttributesRequestBuilderGetRequestConfiguration(RequestConfiguration[CustomAttributesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class CustomAttributesRequestBuilderPostQueryParameters():
        """
        POST custom-attributes
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "rename_conflicting":
                return "renameConflicting"
            return original_name
        
        # Specifies that any inactive (deleted) entity with a conflicting name should be automatically renamedto avoid a conflict. Only supported by specific APIs.
        rename_conflicting: Optional[bool] = None

    
    @dataclass
    class CustomAttributesRequestBuilderPostRequestConfiguration(RequestConfiguration[CustomAttributesRequestBuilderPostQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

