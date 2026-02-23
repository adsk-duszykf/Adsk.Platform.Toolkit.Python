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
    from ....models.auth_token import AuthToken
    from ....models.error import Error
    from .auth_token400_error import AuthToken400Error
    from .token_post_request_body import TokenPostRequestBody

class TokenRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /authentication/v2/token
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new TokenRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/authentication/v2/token", path_parameters)
    
    async def post(self,body: TokenPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[AuthToken]:
        """
        Token endpoint returns access token and refresh token, depending on the request parameters.The endpoint requires Basic Authorization for confidential clients. For public clients, the Authorization Header should not be in the header and `client_id` should be included in the form body.* If `grant_type` is `authorization_code`, it returns 3-legged access token for authorization code grant. * If `grant_type` is `client_credentials`, it returns 2-legged access token for client credentials grant.* If `grant_type` is `refresh_token`, it returns new access token by using the refresh token provided in the request.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[AuthToken]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ....models.error import Error
        from .auth_token400_error import AuthToken400Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": AuthToken400Error,
            "401": Error,
            "429": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.auth_token import AuthToken

        return await self.request_adapter.send_async(request_info, AuthToken, error_mapping)
    
    def to_post_request_information(self,body: TokenPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Token endpoint returns access token and refresh token, depending on the request parameters.The endpoint requires Basic Authorization for confidential clients. For public clients, the Authorization Header should not be in the header and `client_id` should be included in the form body.* If `grant_type` is `authorization_code`, it returns 3-legged access token for authorization code grant. * If `grant_type` is `client_credentials`, it returns 2-legged access token for client credentials grant.* If `grant_type` is `refresh_token`, it returns new access token by using the refresh token provided in the request.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/x-www-form-urlencoded", body)
        return request_info
    
    def with_url(self,raw_url: str) -> TokenRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: TokenRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return TokenRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class TokenRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

