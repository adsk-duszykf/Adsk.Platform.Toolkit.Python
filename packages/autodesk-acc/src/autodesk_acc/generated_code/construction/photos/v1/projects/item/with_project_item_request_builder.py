from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .photos.photos_request_builder import PhotosRequestBuilder
    from .photos_filter.photos_filter_request_builder import PhotosFilterRequestBuilder

class WithProjectItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/photos/v1/projects/{projectId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithProjectItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/photos/v1/projects/{projectId}", path_parameters)
    
    @property
    def photos(self) -> PhotosRequestBuilder:
        """
        The photos property
        """
        from .photos.photos_request_builder import PhotosRequestBuilder

        return PhotosRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def photos_filter(self) -> PhotosFilterRequestBuilder:
        """
        The photosFilter property
        """
        from .photos_filter.photos_filter_request_builder import PhotosFilterRequestBuilder

        return PhotosFilterRequestBuilder(self.request_adapter, self.path_parameters)
    

