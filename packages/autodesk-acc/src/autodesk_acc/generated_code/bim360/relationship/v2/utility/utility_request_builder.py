from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .relationships_writable.relationships_writable_request_builder import RelationshipsWritableRequestBuilder

class UtilityRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /bim360/relationship/v2/utility
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new UtilityRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/bim360/relationship/v2/utility", path_parameters)
    
    @property
    def relationships_writable(self) -> RelationshipsWritableRequestBuilder:
        """
        The relationshipsWritable property
        """
        from .relationships_writable.relationships_writable_request_builder import RelationshipsWritableRequestBuilder

        return RelationshipsWritableRequestBuilder(self.request_adapter, self.path_parameters)
    

