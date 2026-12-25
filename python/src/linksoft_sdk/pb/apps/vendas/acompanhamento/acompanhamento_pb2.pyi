from google.api import annotations_pb2 as _annotations_pb2
from google.api import resource_pb2 as _resource_pb2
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

class CreateRequest(_message.Message):
    __slots__ = ("acompanhamento",)
    ACOMPANHAMENTO_FIELD_NUMBER: _ClassVar[int]
    acompanhamento: Acompanhamento
    def __init__(self, acompanhamento: _Optional[_Union[Acompanhamento, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("acompanhamento",)
    ACOMPANHAMENTO_FIELD_NUMBER: _ClassVar[int]
    acompanhamento: Acompanhamento
    def __init__(self, acompanhamento: _Optional[_Union[Acompanhamento, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "acompanhamento", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    ACOMPANHAMENTO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    acompanhamento: Acompanhamento
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., acompanhamento: _Optional[_Union[Acompanhamento, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("acompanhamento",)
    ACOMPANHAMENTO_FIELD_NUMBER: _ClassVar[int]
    acompanhamento: Acompanhamento
    def __init__(self, acompanhamento: _Optional[_Union[Acompanhamento, _Mapping]] = ...) -> None: ...

class DeleteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "type", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    type: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., type: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("acompanhamento_list",)
    ACOMPANHAMENTO_LIST_FIELD_NUMBER: _ClassVar[int]
    acompanhamento_list: _containers.RepeatedCompositeFieldContainer[Acompanhamento]
    def __init__(self, acompanhamento_list: _Optional[_Iterable[_Union[Acompanhamento, _Mapping]]] = ...) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("acompanhamento",)
    ACOMPANHAMENTO_FIELD_NUMBER: _ClassVar[int]
    acompanhamento: Acompanhamento
    def __init__(self, acompanhamento: _Optional[_Union[Acompanhamento, _Mapping]] = ...) -> None: ...

class ResetDefaultsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ResetDefaultsResponse(_message.Message):
    __slots__ = ("acompanhamento_list",)
    ACOMPANHAMENTO_LIST_FIELD_NUMBER: _ClassVar[int]
    acompanhamento_list: _containers.RepeatedCompositeFieldContainer[Acompanhamento]
    def __init__(self, acompanhamento_list: _Optional[_Iterable[_Union[Acompanhamento, _Mapping]]] = ...) -> None: ...

class Acompanhamento(_message.Message):
    __slots__ = ("id", "fields", "name", "code", "color", "description", "type", "default", "active", "order", "locks_editing", "pipeline", "rules", "requested_documents")
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    LOCKS_EDITING_FIELD_NUMBER: _ClassVar[int]
    PIPELINE_FIELD_NUMBER: _ClassVar[int]
    RULES_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_DOCUMENTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    fields: _metadata_pb2.BasicFields
    name: str
    code: str
    color: str
    description: str
    type: str
    default: bool
    active: bool
    order: int
    locks_editing: bool
    pipeline: str
    rules: _containers.RepeatedCompositeFieldContainer[StageRule]
    requested_documents: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., name: _Optional[str] = ..., code: _Optional[str] = ..., color: _Optional[str] = ..., description: _Optional[str] = ..., type: _Optional[str] = ..., default: _Optional[bool] = ..., active: _Optional[bool] = ..., order: _Optional[int] = ..., locks_editing: _Optional[bool] = ..., pipeline: _Optional[str] = ..., rules: _Optional[_Iterable[_Union[StageRule, _Mapping]]] = ..., requested_documents: _Optional[_Iterable[str]] = ...) -> None: ...

class StageRule(_message.Message):
    __slots__ = ("id", "trigger", "days", "send_at_time", "repeat_daily", "actions")
    ID_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    SEND_AT_TIME_FIELD_NUMBER: _ClassVar[int]
    REPEAT_DAILY_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_FIELD_NUMBER: _ClassVar[int]
    id: str
    trigger: str
    days: int
    send_at_time: str
    repeat_daily: bool
    actions: _containers.RepeatedCompositeFieldContainer[StageAction]
    def __init__(self, id: _Optional[str] = ..., trigger: _Optional[str] = ..., days: _Optional[int] = ..., send_at_time: _Optional[str] = ..., repeat_daily: _Optional[bool] = ..., actions: _Optional[_Iterable[_Union[StageAction, _Mapping]]] = ...) -> None: ...

class StageAction(_message.Message):
    __slots__ = ("type", "channels", "message", "only_seller", "stage_id", "email_template_id", "whatsapp_template_id", "person_id")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ONLY_SELLER_FIELD_NUMBER: _ClassVar[int]
    STAGE_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    type: str
    channels: _containers.RepeatedScalarFieldContainer[str]
    message: str
    only_seller: bool
    stage_id: str
    email_template_id: str
    whatsapp_template_id: str
    person_id: str
    def __init__(self, type: _Optional[str] = ..., channels: _Optional[_Iterable[str]] = ..., message: _Optional[str] = ..., only_seller: _Optional[bool] = ..., stage_id: _Optional[str] = ..., email_template_id: _Optional[str] = ..., whatsapp_template_id: _Optional[str] = ..., person_id: _Optional[str] = ...) -> None: ...
