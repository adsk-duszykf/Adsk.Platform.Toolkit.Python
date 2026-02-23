from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_photo_item_request_builder import WithPhotoItemRequestBuilder

class PhotosRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /construction/photos/v1/projects/{projectId}/photos
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new PhotosRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/construction/photos/v1/projects/{projectId}/photos", path_parameters)
    
    def by_photo_id(self,photo_id: str) -> WithPhotoItemRequestBuilder:
        """
        Gets an item from the Autodesk.ACC.construction.photos.v1.projects.item.photos.item collection
        param photo_id: Unique identifier of the item
        Returns: WithPhotoItemRequestBuilder
        """
        if photo_id is None:
            raise TypeError("photo_id cannot be null.")
        from .item.with_photo_item_request_builder import WithPhotoItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["photoId"] = photo_id
        return WithPhotoItemRequestBuilder(self.request_adapter, url_tpl_params)
    

