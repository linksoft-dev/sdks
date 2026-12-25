from google.api import annotations_pb2 as _annotations_pb2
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

class QuickReply(_message.Message):
    __slots__ = ("id", "shortcut", "message", "basic_fields")
    ID_FIELD_NUMBER: _ClassVar[int]
    SHORTCUT_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    shortcut: str
    message: str
    basic_fields: _metadata_pb2.BasicFields
    def __init__(self, id: _Optional[str] = ..., shortcut: _Optional[str] = ..., message: _Optional[str] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...

class CreateQuickReplyRequest(_message.Message):
    __slots__ = ("quick_reply",)
    QUICK_REPLY_FIELD_NUMBER: _ClassVar[int]
    quick_reply: QuickReply
    def __init__(self, quick_reply: _Optional[_Union[QuickReply, _Mapping]] = ...) -> None: ...

class CreateQuickReplyResponse(_message.Message):
    __slots__ = ("quick_reply",)
    QUICK_REPLY_FIELD_NUMBER: _ClassVar[int]
    quick_reply: QuickReply
    def __init__(self, quick_reply: _Optional[_Union[QuickReply, _Mapping]] = ...) -> None: ...

class UpdateQuickReplyRequest(_message.Message):
    __slots__ = ("id", "quick_reply", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    QUICK_REPLY_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    quick_reply: QuickReply
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., quick_reply: _Optional[_Union[QuickReply, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateQuickReplyResponse(_message.Message):
    __slots__ = ("quick_reply",)
    QUICK_REPLY_FIELD_NUMBER: _ClassVar[int]
    quick_reply: QuickReply
    def __init__(self, quick_reply: _Optional[_Union[QuickReply, _Mapping]] = ...) -> None: ...

class DeleteQuickReplyRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteQuickReplyResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetQuickReplyRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetQuickReplyResponse(_message.Message):
    __slots__ = ("quick_reply",)
    QUICK_REPLY_FIELD_NUMBER: _ClassVar[int]
    quick_reply: QuickReply
    def __init__(self, quick_reply: _Optional[_Union[QuickReply, _Mapping]] = ...) -> None: ...

class ListQuickReplyRequest(_message.Message):
    __slots__ = ("ids", "page_size", "page_token", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListQuickReplyResponse(_message.Message):
    __slots__ = ("quickReplyList", "next_page_token")
    QUICKREPLYLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    quickReplyList: _containers.RepeatedCompositeFieldContainer[QuickReply]
    next_page_token: str
    def __init__(self, quickReplyList: _Optional[_Iterable[_Union[QuickReply, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
