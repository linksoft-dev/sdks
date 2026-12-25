import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PartnershipService(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "partnership_id", "service_id", "service_name", "amount", "commission", "notes", "inactive", "inactive_reason", "inactive_at", "fields", "description", "categoria_id", "categoria_nome", "especialidade_id", "especialidade_nome", "contract_exempt")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_REASON_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_AT_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CATEGORIA_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORIA_NOME_FIELD_NUMBER: _ClassVar[int]
    ESPECIALIDADE_ID_FIELD_NUMBER: _ClassVar[int]
    ESPECIALIDADE_NOME_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_EXEMPT_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    partnership_id: str
    service_id: str
    service_name: str
    amount: float
    commission: float
    notes: str
    inactive: bool
    inactive_reason: str
    inactive_at: _timestamp_pb2.Timestamp
    fields: _metadata_pb2.BasicFields
    description: str
    categoria_id: str
    categoria_nome: str
    especialidade_id: str
    especialidade_nome: str
    contract_exempt: bool
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., partnership_id: _Optional[str] = ..., service_id: _Optional[str] = ..., service_name: _Optional[str] = ..., amount: _Optional[float] = ..., commission: _Optional[float] = ..., notes: _Optional[str] = ..., inactive: _Optional[bool] = ..., inactive_reason: _Optional[str] = ..., inactive_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., description: _Optional[str] = ..., categoria_id: _Optional[str] = ..., categoria_nome: _Optional[str] = ..., especialidade_id: _Optional[str] = ..., especialidade_nome: _Optional[str] = ..., contract_exempt: _Optional[bool] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("partnership_service",)
    PARTNERSHIP_SERVICE_FIELD_NUMBER: _ClassVar[int]
    partnership_service: PartnershipService
    def __init__(self, partnership_service: _Optional[_Union[PartnershipService, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("partnership_service",)
    PARTNERSHIP_SERVICE_FIELD_NUMBER: _ClassVar[int]
    partnership_service: PartnershipService
    def __init__(self, partnership_service: _Optional[_Union[PartnershipService, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "partnership_service", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_SERVICE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    partnership_service: PartnershipService
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., partnership_service: _Optional[_Union[PartnershipService, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("partnership_service",)
    PARTNERSHIP_SERVICE_FIELD_NUMBER: _ClassVar[int]
    partnership_service: PartnershipService
    def __init__(self, partnership_service: _Optional[_Union[PartnershipService, _Mapping]] = ...) -> None: ...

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
    __slots__ = ("partnership_service",)
    PARTNERSHIP_SERVICE_FIELD_NUMBER: _ClassVar[int]
    partnership_service: PartnershipService
    def __init__(self, partnership_service: _Optional[_Union[PartnershipService, _Mapping]] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "partnership_id", "service_id", "page_size", "page_token", "filter", "situation", "professional_id")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    SITUATION_FIELD_NUMBER: _ClassVar[int]
    PROFESSIONAL_ID_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    partnership_id: str
    service_id: str
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    situation: str
    professional_id: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., partnership_id: _Optional[str] = ..., service_id: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., situation: _Optional[str] = ..., professional_id: _Optional[str] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("partnership_service_list", "next_page_token")
    PARTNERSHIP_SERVICE_LIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    partnership_service_list: _containers.RepeatedCompositeFieldContainer[PartnershipService]
    next_page_token: str
    def __init__(self, partnership_service_list: _Optional[_Iterable[_Union[PartnershipService, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class TableItem(_message.Message):
    __slots__ = ("service_id", "service_code", "service_name", "amount", "commission", "in_table")
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_CODE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    IN_TABLE_FIELD_NUMBER: _ClassVar[int]
    service_id: str
    service_code: str
    service_name: str
    amount: float
    commission: float
    in_table: bool
    def __init__(self, service_id: _Optional[str] = ..., service_code: _Optional[str] = ..., service_name: _Optional[str] = ..., amount: _Optional[float] = ..., commission: _Optional[float] = ..., in_table: _Optional[bool] = ...) -> None: ...

class ReadTableAiRequest(_message.Message):
    __slots__ = ("partnership_id", "image", "mime_type", "text", "spreadsheet", "file_name", "ai_integration_id")
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SPREADSHEET_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    AI_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    partnership_id: str
    image: bytes
    mime_type: str
    text: str
    spreadsheet: bytes
    file_name: str
    ai_integration_id: str
    def __init__(self, partnership_id: _Optional[str] = ..., image: _Optional[bytes] = ..., mime_type: _Optional[str] = ..., text: _Optional[str] = ..., spreadsheet: _Optional[bytes] = ..., file_name: _Optional[str] = ..., ai_integration_id: _Optional[str] = ...) -> None: ...

class ReadTableAiResponse(_message.Message):
    __slots__ = ("items", "warnings")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    WARNINGS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[TableItem]
    warnings: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, items: _Optional[_Iterable[_Union[TableItem, _Mapping]]] = ..., warnings: _Optional[_Iterable[str]] = ...) -> None: ...

class ImportRequest(_message.Message):
    __slots__ = ("partnership_id", "items", "especialidade_id", "especialidade_nome")
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    ESPECIALIDADE_ID_FIELD_NUMBER: _ClassVar[int]
    ESPECIALIDADE_NOME_FIELD_NUMBER: _ClassVar[int]
    partnership_id: str
    items: _containers.RepeatedCompositeFieldContainer[TableItem]
    especialidade_id: str
    especialidade_nome: str
    def __init__(self, partnership_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[TableItem, _Mapping]]] = ..., especialidade_id: _Optional[str] = ..., especialidade_nome: _Optional[str] = ...) -> None: ...

class ImportResponse(_message.Message):
    __slots__ = ("added", "updated", "services_created")
    ADDED_FIELD_NUMBER: _ClassVar[int]
    UPDATED_FIELD_NUMBER: _ClassVar[int]
    SERVICES_CREATED_FIELD_NUMBER: _ClassVar[int]
    added: int
    updated: int
    services_created: int
    def __init__(self, added: _Optional[int] = ..., updated: _Optional[int] = ..., services_created: _Optional[int] = ...) -> None: ...
