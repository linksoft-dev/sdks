import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.integrations import integrations_pb2 as _integrations_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FileApprovalStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FILE_APPROVAL_STATUS_UNSPECIFIED: _ClassVar[FileApprovalStatus]
    FILE_APPROVAL_STATUS_PENDING: _ClassVar[FileApprovalStatus]
    FILE_APPROVAL_STATUS_APPROVED: _ClassVar[FileApprovalStatus]
    FILE_APPROVAL_STATUS_REJECTED: _ClassVar[FileApprovalStatus]

class ExternalMediaProviderSourceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EXTERNAL_MEDIA_PROVIDER_SOURCE_TYPE_UNSPECIFIED: _ClassVar[ExternalMediaProviderSourceType]
    EXTERNAL_MEDIA_PROVIDER_SOURCE_TYPE_NATIVE: _ClassVar[ExternalMediaProviderSourceType]
    EXTERNAL_MEDIA_PROVIDER_SOURCE_TYPE_INTEGRATION: _ClassVar[ExternalMediaProviderSourceType]

class ExternalMediaType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EXTERNAL_MEDIA_TYPE_UNSPECIFIED: _ClassVar[ExternalMediaType]
    EXTERNAL_MEDIA_TYPE_IMAGE: _ClassVar[ExternalMediaType]
    EXTERNAL_MEDIA_TYPE_VIDEO: _ClassVar[ExternalMediaType]
FILE_APPROVAL_STATUS_UNSPECIFIED: FileApprovalStatus
FILE_APPROVAL_STATUS_PENDING: FileApprovalStatus
FILE_APPROVAL_STATUS_APPROVED: FileApprovalStatus
FILE_APPROVAL_STATUS_REJECTED: FileApprovalStatus
EXTERNAL_MEDIA_PROVIDER_SOURCE_TYPE_UNSPECIFIED: ExternalMediaProviderSourceType
EXTERNAL_MEDIA_PROVIDER_SOURCE_TYPE_NATIVE: ExternalMediaProviderSourceType
EXTERNAL_MEDIA_PROVIDER_SOURCE_TYPE_INTEGRATION: ExternalMediaProviderSourceType
EXTERNAL_MEDIA_TYPE_UNSPECIFIED: ExternalMediaType
EXTERNAL_MEDIA_TYPE_IMAGE: ExternalMediaType
EXTERNAL_MEDIA_TYPE_VIDEO: ExternalMediaType

class File(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "path", "file_id", "file_name", "file_extension", "file_size", "content_type", "temp", "file_hash", "file_type", "path_table", "base64_content", "history", "name", "link", "bucket_name", "provider", "provider_link", "actions", "download_count", "is_public", "approval_status", "approval_note", "restricted")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_EXTENSION_FIELD_NUMBER: _ClassVar[int]
    FILE_SIZE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    TEMP_FIELD_NUMBER: _ClassVar[int]
    FILE_HASH_FIELD_NUMBER: _ClassVar[int]
    FILE_TYPE_FIELD_NUMBER: _ClassVar[int]
    PATH_TABLE_FIELD_NUMBER: _ClassVar[int]
    BASE64_CONTENT_FIELD_NUMBER: _ClassVar[int]
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    BUCKET_NAME_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_LINK_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    IS_PUBLIC_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_STATUS_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_NOTE_FIELD_NUMBER: _ClassVar[int]
    RESTRICTED_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    path: str
    file_id: str
    file_name: str
    file_extension: str
    file_size: int
    content_type: str
    temp: bool
    file_hash: str
    file_type: str
    path_table: str
    base64_content: str
    history: _containers.RepeatedCompositeFieldContainer[FileHistory]
    name: str
    link: str
    bucket_name: str
    provider: str
    provider_link: str
    actions: _containers.RepeatedCompositeFieldContainer[FileAction]
    download_count: int
    is_public: bool
    approval_status: FileApprovalStatus
    approval_note: str
    restricted: bool
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., path: _Optional[str] = ..., file_id: _Optional[str] = ..., file_name: _Optional[str] = ..., file_extension: _Optional[str] = ..., file_size: _Optional[int] = ..., content_type: _Optional[str] = ..., temp: _Optional[bool] = ..., file_hash: _Optional[str] = ..., file_type: _Optional[str] = ..., path_table: _Optional[str] = ..., base64_content: _Optional[str] = ..., history: _Optional[_Iterable[_Union[FileHistory, _Mapping]]] = ..., name: _Optional[str] = ..., link: _Optional[str] = ..., bucket_name: _Optional[str] = ..., provider: _Optional[str] = ..., provider_link: _Optional[str] = ..., actions: _Optional[_Iterable[_Union[FileAction, _Mapping]]] = ..., download_count: _Optional[int] = ..., is_public: _Optional[bool] = ..., approval_status: _Optional[_Union[FileApprovalStatus, str]] = ..., approval_note: _Optional[str] = ..., restricted: _Optional[bool] = ...) -> None: ...

class FileAction(_message.Message):
    __slots__ = ("action_type", "timestamp", "origin", "user_id", "user_name", "metadata")
    class MetadataEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ACTION_TYPE_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    action_type: str
    timestamp: _timestamp_pb2.Timestamp
    origin: str
    user_id: str
    user_name: str
    metadata: _containers.ScalarMap[str, str]
    def __init__(self, action_type: _Optional[str] = ..., timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., origin: _Optional[str] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., metadata: _Optional[_Mapping[str, str]] = ...) -> None: ...

class FileHistory(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "created_by", "updated_by", "action")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    created_by: str
    updated_by: str
    action: str
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_by: _Optional[str] = ..., updated_by: _Optional[str] = ..., action: _Optional[str] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("file", "skip_upload")
    FILE_FIELD_NUMBER: _ClassVar[int]
    SKIP_UPLOAD_FIELD_NUMBER: _ClassVar[int]
    file: File
    skip_upload: bool
    def __init__(self, file: _Optional[_Union[File, _Mapping]] = ..., skip_upload: _Optional[bool] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("file",)
    FILE_FIELD_NUMBER: _ClassVar[int]
    file: File
    def __init__(self, file: _Optional[_Union[File, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "file", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    FILE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    file: File
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., file: _Optional[_Union[File, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("file",)
    FILE_FIELD_NUMBER: _ClassVar[int]
    file: File
    def __init__(self, file: _Optional[_Union[File, _Mapping]] = ...) -> None: ...

class DeleteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("file", "base64_content")
    FILE_FIELD_NUMBER: _ClassVar[int]
    BASE64_CONTENT_FIELD_NUMBER: _ClassVar[int]
    file: File
    base64_content: str
    def __init__(self, file: _Optional[_Union[File, _Mapping]] = ..., base64_content: _Optional[str] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "page_size", "page_token", "filter", "file_ids", "with_link")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    WITH_LINK_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    with_link: bool
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., file_ids: _Optional[_Iterable[str]] = ..., with_link: _Optional[bool] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("fileList", "next_page_token")
    FILELIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    fileList: _containers.RepeatedCompositeFieldContainer[File]
    next_page_token: str
    def __init__(self, fileList: _Optional[_Iterable[_Union[File, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class BatchSaveRequest(_message.Message):
    __slots__ = ("files", "skip_upload")
    FILES_FIELD_NUMBER: _ClassVar[int]
    SKIP_UPLOAD_FIELD_NUMBER: _ClassVar[int]
    files: _containers.RepeatedCompositeFieldContainer[File]
    skip_upload: bool
    def __init__(self, files: _Optional[_Iterable[_Union[File, _Mapping]]] = ..., skip_upload: _Optional[bool] = ...) -> None: ...

class BatchSaveResponse(_message.Message):
    __slots__ = ("files",)
    FILES_FIELD_NUMBER: _ClassVar[int]
    files: _containers.RepeatedCompositeFieldContainer[File]
    def __init__(self, files: _Optional[_Iterable[_Union[File, _Mapping]]] = ...) -> None: ...

class GetSignedUrlRequest(_message.Message):
    __slots__ = ("ids", "links", "service_download")
    IDS_FIELD_NUMBER: _ClassVar[int]
    LINKS_FIELD_NUMBER: _ClassVar[int]
    SERVICE_DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    links: _containers.RepeatedScalarFieldContainer[str]
    service_download: bool
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., links: _Optional[_Iterable[str]] = ..., service_download: _Optional[bool] = ...) -> None: ...

class SignedUrlResult(_message.Message):
    __slots__ = ("signed_url", "file_id", "file_hash", "header_name", "header_value")
    SIGNED_URL_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_HASH_FIELD_NUMBER: _ClassVar[int]
    HEADER_NAME_FIELD_NUMBER: _ClassVar[int]
    HEADER_VALUE_FIELD_NUMBER: _ClassVar[int]
    signed_url: str
    file_id: str
    file_hash: str
    header_name: str
    header_value: str
    def __init__(self, signed_url: _Optional[str] = ..., file_id: _Optional[str] = ..., file_hash: _Optional[str] = ..., header_name: _Optional[str] = ..., header_value: _Optional[str] = ...) -> None: ...

class GetSignedUrlResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[SignedUrlResult]
    def __init__(self, results: _Optional[_Iterable[_Union[SignedUrlResult, _Mapping]]] = ...) -> None: ...

class DownloadFileRequest(_message.Message):
    __slots__ = ("id", "file_hash", "path")
    ID_FIELD_NUMBER: _ClassVar[int]
    FILE_HASH_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    id: str
    file_hash: str
    path: str
    def __init__(self, id: _Optional[str] = ..., file_hash: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class DownloadFileResponse(_message.Message):
    __slots__ = ("data", "file_name", "content_type")
    DATA_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    data: bytes
    file_name: str
    content_type: str
    def __init__(self, data: _Optional[bytes] = ..., file_name: _Optional[str] = ..., content_type: _Optional[str] = ...) -> None: ...

class ExternalMediaProvider(_message.Message):
    __slots__ = ("id", "name", "provider", "source_type", "integration_id", "help_text")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    HELP_TEXT_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    provider: _integrations_pb2.Provider
    source_type: ExternalMediaProviderSourceType
    integration_id: str
    help_text: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., provider: _Optional[_Union[_integrations_pb2.Provider, str]] = ..., source_type: _Optional[_Union[ExternalMediaProviderSourceType, str]] = ..., integration_id: _Optional[str] = ..., help_text: _Optional[str] = ...) -> None: ...

class ExternalMediaItem(_message.Message):
    __slots__ = ("id", "provider_id", "media_type", "title", "description", "url", "thumbnail_url", "source_page_url", "author_name", "author_url", "width", "height", "file_extension")
    ID_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_ID_FIELD_NUMBER: _ClassVar[int]
    MEDIA_TYPE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_URL_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PAGE_URL_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_URL_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    FILE_EXTENSION_FIELD_NUMBER: _ClassVar[int]
    id: str
    provider_id: str
    media_type: ExternalMediaType
    title: str
    description: str
    url: str
    thumbnail_url: str
    source_page_url: str
    author_name: str
    author_url: str
    width: int
    height: int
    file_extension: str
    def __init__(self, id: _Optional[str] = ..., provider_id: _Optional[str] = ..., media_type: _Optional[_Union[ExternalMediaType, str]] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., url: _Optional[str] = ..., thumbnail_url: _Optional[str] = ..., source_page_url: _Optional[str] = ..., author_name: _Optional[str] = ..., author_url: _Optional[str] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., file_extension: _Optional[str] = ...) -> None: ...

class GetStorageUsageRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetStorageUsageResponse(_message.Message):
    __slots__ = ("plan", "used_bytes", "max_total_bytes", "max_file_bytes")
    PLAN_FIELD_NUMBER: _ClassVar[int]
    USED_BYTES_FIELD_NUMBER: _ClassVar[int]
    MAX_TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    MAX_FILE_BYTES_FIELD_NUMBER: _ClassVar[int]
    plan: str
    used_bytes: int
    max_total_bytes: int
    max_file_bytes: int
    def __init__(self, plan: _Optional[str] = ..., used_bytes: _Optional[int] = ..., max_total_bytes: _Optional[int] = ..., max_file_bytes: _Optional[int] = ...) -> None: ...

class ListExternalMediaProvidersRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListExternalMediaProvidersResponse(_message.Message):
    __slots__ = ("providers",)
    PROVIDERS_FIELD_NUMBER: _ClassVar[int]
    providers: _containers.RepeatedCompositeFieldContainer[ExternalMediaProvider]
    def __init__(self, providers: _Optional[_Iterable[_Union[ExternalMediaProvider, _Mapping]]] = ...) -> None: ...

class SearchExternalMediaRequest(_message.Message):
    __slots__ = ("provider_id", "query", "page", "page_size")
    PROVIDER_ID_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    provider_id: str
    query: str
    page: int
    page_size: int
    def __init__(self, provider_id: _Optional[str] = ..., query: _Optional[str] = ..., page: _Optional[int] = ..., page_size: _Optional[int] = ...) -> None: ...

class SearchExternalMediaResponse(_message.Message):
    __slots__ = ("items", "page", "page_size", "has_next_page")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    HAS_NEXT_PAGE_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[ExternalMediaItem]
    page: int
    page_size: int
    has_next_page: bool
    def __init__(self, items: _Optional[_Iterable[_Union[ExternalMediaItem, _Mapping]]] = ..., page: _Optional[int] = ..., page_size: _Optional[int] = ..., has_next_page: _Optional[bool] = ...) -> None: ...

class ImportExternalMediaRequest(_message.Message):
    __slots__ = ("provider_id", "url", "title", "file_name", "path_table", "source_page_url", "author_name", "author_url", "media_type")
    PROVIDER_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    PATH_TABLE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PAGE_URL_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_URL_FIELD_NUMBER: _ClassVar[int]
    MEDIA_TYPE_FIELD_NUMBER: _ClassVar[int]
    provider_id: str
    url: str
    title: str
    file_name: str
    path_table: str
    source_page_url: str
    author_name: str
    author_url: str
    media_type: ExternalMediaType
    def __init__(self, provider_id: _Optional[str] = ..., url: _Optional[str] = ..., title: _Optional[str] = ..., file_name: _Optional[str] = ..., path_table: _Optional[str] = ..., source_page_url: _Optional[str] = ..., author_name: _Optional[str] = ..., author_url: _Optional[str] = ..., media_type: _Optional[_Union[ExternalMediaType, str]] = ...) -> None: ...

class ImportExternalMediaResponse(_message.Message):
    __slots__ = ("file", "media")
    FILE_FIELD_NUMBER: _ClassVar[int]
    MEDIA_FIELD_NUMBER: _ClassVar[int]
    file: File
    media: ExternalMediaItem
    def __init__(self, file: _Optional[_Union[File, _Mapping]] = ..., media: _Optional[_Union[ExternalMediaItem, _Mapping]] = ...) -> None: ...
