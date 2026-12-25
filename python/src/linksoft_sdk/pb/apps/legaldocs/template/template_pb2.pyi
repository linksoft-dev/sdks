import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LegalTemplate(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "name", "description", "category", "source_type", "inactive", "alert_days", "html")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_FIELD_NUMBER: _ClassVar[int]
    ALERT_DAYS_FIELD_NUMBER: _ClassVar[int]
    HTML_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    name: str
    description: str
    category: str
    source_type: str
    inactive: bool
    alert_days: int
    html: str
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., category: _Optional[str] = ..., source_type: _Optional[str] = ..., inactive: _Optional[bool] = ..., alert_days: _Optional[int] = ..., html: _Optional[str] = ...) -> None: ...

class CreateLegalTemplateRequest(_message.Message):
    __slots__ = ("legal_template",)
    LEGAL_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    legal_template: LegalTemplate
    def __init__(self, legal_template: _Optional[_Union[LegalTemplate, _Mapping]] = ...) -> None: ...

class CreateLegalTemplateResponse(_message.Message):
    __slots__ = ("legal_template",)
    LEGAL_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    legal_template: LegalTemplate
    def __init__(self, legal_template: _Optional[_Union[LegalTemplate, _Mapping]] = ...) -> None: ...

class UpdateLegalTemplateRequest(_message.Message):
    __slots__ = ("id", "legal_template", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGAL_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    legal_template: LegalTemplate
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., legal_template: _Optional[_Union[LegalTemplate, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateLegalTemplateResponse(_message.Message):
    __slots__ = ("legal_template",)
    LEGAL_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    legal_template: LegalTemplate
    def __init__(self, legal_template: _Optional[_Union[LegalTemplate, _Mapping]] = ...) -> None: ...

class DeleteLegalTemplateRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteLegalTemplateResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLegalTemplateRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetLegalTemplateResponse(_message.Message):
    __slots__ = ("legal_template",)
    LEGAL_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    legal_template: LegalTemplate
    def __init__(self, legal_template: _Optional[_Union[LegalTemplate, _Mapping]] = ...) -> None: ...

class ListLegalTemplateRequest(_message.Message):
    __slots__ = ("ids", "source_type", "filter", "only_active")
    IDS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ONLY_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    source_type: str
    filter: _filter_pb2.Filter
    only_active: bool
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., source_type: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., only_active: _Optional[bool] = ...) -> None: ...

class ListLegalTemplateResponse(_message.Message):
    __slots__ = ("legal_template_list",)
    LEGAL_TEMPLATE_LIST_FIELD_NUMBER: _ClassVar[int]
    legal_template_list: _containers.RepeatedCompositeFieldContainer[LegalTemplate]
    def __init__(self, legal_template_list: _Optional[_Iterable[_Union[LegalTemplate, _Mapping]]] = ...) -> None: ...
