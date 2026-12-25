import datetime

from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AgentLessonStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AGENT_LESSON_STATUS_UNSPECIFIED: _ClassVar[AgentLessonStatus]
    AGENT_LESSON_STATUS_SUGGESTED: _ClassVar[AgentLessonStatus]
    AGENT_LESSON_STATUS_ACCEPTED: _ClassVar[AgentLessonStatus]
    AGENT_LESSON_STATUS_REJECTED: _ClassVar[AgentLessonStatus]
    AGENT_LESSON_STATUS_REPLACED: _ClassVar[AgentLessonStatus]

class AgentLessonOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AGENT_LESSON_ORIGIN_UNSPECIFIED: _ClassVar[AgentLessonOrigin]
    AGENT_LESSON_ORIGIN_CONVERSATION: _ClassVar[AgentLessonOrigin]
    AGENT_LESSON_ORIGIN_IMPORT: _ClassVar[AgentLessonOrigin]
    AGENT_LESSON_ORIGIN_MANUAL: _ClassVar[AgentLessonOrigin]
AGENT_LESSON_STATUS_UNSPECIFIED: AgentLessonStatus
AGENT_LESSON_STATUS_SUGGESTED: AgentLessonStatus
AGENT_LESSON_STATUS_ACCEPTED: AgentLessonStatus
AGENT_LESSON_STATUS_REJECTED: AgentLessonStatus
AGENT_LESSON_STATUS_REPLACED: AgentLessonStatus
AGENT_LESSON_ORIGIN_UNSPECIFIED: AgentLessonOrigin
AGENT_LESSON_ORIGIN_CONVERSATION: AgentLessonOrigin
AGENT_LESSON_ORIGIN_IMPORT: AgentLessonOrigin
AGENT_LESSON_ORIGIN_MANUAL: AgentLessonOrigin

class AgentLesson(_message.Message):
    __slots__ = ("id", "agent_id", "title", "content", "status", "origin", "reason", "evidence", "source_type", "source_id", "source_title", "replaces_lesson_id", "reviewed_at", "basic_fields")
    ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TITLE_FIELD_NUMBER: _ClassVar[int]
    REPLACES_LESSON_ID_FIELD_NUMBER: _ClassVar[int]
    REVIEWED_AT_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    agent_id: str
    title: str
    content: str
    status: AgentLessonStatus
    origin: AgentLessonOrigin
    reason: str
    evidence: str
    source_type: str
    source_id: str
    source_title: str
    replaces_lesson_id: str
    reviewed_at: _timestamp_pb2.Timestamp
    basic_fields: _metadata_pb2.BasicFields
    def __init__(self, id: _Optional[str] = ..., agent_id: _Optional[str] = ..., title: _Optional[str] = ..., content: _Optional[str] = ..., status: _Optional[_Union[AgentLessonStatus, str]] = ..., origin: _Optional[_Union[AgentLessonOrigin, str]] = ..., reason: _Optional[str] = ..., evidence: _Optional[str] = ..., source_type: _Optional[str] = ..., source_id: _Optional[str] = ..., source_title: _Optional[str] = ..., replaces_lesson_id: _Optional[str] = ..., reviewed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...
