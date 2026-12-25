import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.apps.message import message_pb2 as _message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CaseAuthorType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CASE_AUTHOR_TYPE_UNSPECIFIED: _ClassVar[CaseAuthorType]
    CASE_AUTHOR_TYPE_VISITOR: _ClassVar[CaseAuthorType]
    CASE_AUTHOR_TYPE_OPERATOR: _ClassVar[CaseAuthorType]
    CASE_AUTHOR_TYPE_SYSTEM: _ClassVar[CaseAuthorType]
    CASE_AUTHOR_TYPE_BOT: _ClassVar[CaseAuthorType]
CASE_AUTHOR_TYPE_UNSPECIFIED: CaseAuthorType
CASE_AUTHOR_TYPE_VISITOR: CaseAuthorType
CASE_AUTHOR_TYPE_OPERATOR: CaseAuthorType
CASE_AUTHOR_TYPE_SYSTEM: CaseAuthorType
CASE_AUTHOR_TYPE_BOT: CaseAuthorType

class CaseInteraction(_message.Message):
    __slots__ = ("id", "case_id", "author_id", "author_name", "author_type", "content", "is_internal", "attachments", "channel", "channel_metadata", "reply_to_interaction_id", "reply_preview", "deleted", "created_at", "updated_at", "edited_at", "author_avatar", "channel_id", "channel_name", "reactions", "link_preview")
    class ChannelMetadataEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    IS_INTERNAL_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_METADATA_FIELD_NUMBER: _ClassVar[int]
    REPLY_TO_INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    REPLY_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    EDITED_AT_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_AVATAR_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_NAME_FIELD_NUMBER: _ClassVar[int]
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    LINK_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    id: str
    case_id: str
    author_id: str
    author_name: str
    author_type: CaseAuthorType
    content: str
    is_internal: bool
    attachments: _containers.RepeatedCompositeFieldContainer[CaseAttachment]
    channel: _message_pb2.Channel
    channel_metadata: _containers.ScalarMap[str, str]
    reply_to_interaction_id: str
    reply_preview: CaseReplyPreview
    deleted: bool
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    edited_at: _timestamp_pb2.Timestamp
    author_avatar: str
    channel_id: str
    channel_name: str
    reactions: _containers.RepeatedCompositeFieldContainer[CaseReaction]
    link_preview: CaseLinkPreview
    def __init__(self, id: _Optional[str] = ..., case_id: _Optional[str] = ..., author_id: _Optional[str] = ..., author_name: _Optional[str] = ..., author_type: _Optional[_Union[CaseAuthorType, str]] = ..., content: _Optional[str] = ..., is_internal: _Optional[bool] = ..., attachments: _Optional[_Iterable[_Union[CaseAttachment, _Mapping]]] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., channel_metadata: _Optional[_Mapping[str, str]] = ..., reply_to_interaction_id: _Optional[str] = ..., reply_preview: _Optional[_Union[CaseReplyPreview, _Mapping]] = ..., deleted: _Optional[bool] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., edited_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., author_avatar: _Optional[str] = ..., channel_id: _Optional[str] = ..., channel_name: _Optional[str] = ..., reactions: _Optional[_Iterable[_Union[CaseReaction, _Mapping]]] = ..., link_preview: _Optional[_Union[CaseLinkPreview, _Mapping]] = ...) -> None: ...

class CaseLinkPreview(_message.Message):
    __slots__ = ("url", "title", "description", "site", "image_file_id")
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SITE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    url: str
    title: str
    description: str
    site: str
    image_file_id: str
    def __init__(self, url: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., site: _Optional[str] = ..., image_file_id: _Optional[str] = ...) -> None: ...

class CaseReaction(_message.Message):
    __slots__ = ("emoji", "author_id", "author_name", "author_type", "created_at")
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_TYPE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    emoji: str
    author_id: str
    author_name: str
    author_type: CaseAuthorType
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, emoji: _Optional[str] = ..., author_id: _Optional[str] = ..., author_name: _Optional[str] = ..., author_type: _Optional[_Union[CaseAuthorType, str]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CaseAttachment(_message.Message):
    __slots__ = ("file_id", "file_hash", "link", "name", "format", "size", "content_type", "transcription")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_HASH_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    TRANSCRIPTION_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    file_hash: str
    link: str
    name: str
    format: str
    size: int
    content_type: str
    transcription: str
    def __init__(self, file_id: _Optional[str] = ..., file_hash: _Optional[str] = ..., link: _Optional[str] = ..., name: _Optional[str] = ..., format: _Optional[str] = ..., size: _Optional[int] = ..., content_type: _Optional[str] = ..., transcription: _Optional[str] = ...) -> None: ...

class CaseAttachmentUpload(_message.Message):
    __slots__ = ("name", "base64_content", "content_type", "url")
    NAME_FIELD_NUMBER: _ClassVar[int]
    BASE64_CONTENT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    name: str
    base64_content: str
    content_type: str
    url: str
    def __init__(self, name: _Optional[str] = ..., base64_content: _Optional[str] = ..., content_type: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class CaseReplyPreview(_message.Message):
    __slots__ = ("interaction_id", "author_name", "content", "channel")
    INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    interaction_id: str
    author_name: str
    content: str
    channel: _message_pb2.Channel
    def __init__(self, interaction_id: _Optional[str] = ..., author_name: _Optional[str] = ..., content: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ...) -> None: ...
