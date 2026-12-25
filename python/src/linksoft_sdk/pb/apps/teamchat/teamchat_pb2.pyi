import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Availability(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AVAILABILITY_AVAILABLE: _ClassVar[Availability]
    AVAILABILITY_AWAY: _ClassVar[Availability]
    AVAILABILITY_UNAVAILABLE: _ClassVar[Availability]

class NotifyMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NOTIFY_MODE_ALL: _ClassVar[NotifyMode]
    NOTIFY_MODE_MENTIONS: _ClassVar[NotifyMode]
    NOTIFY_MODE_NONE: _ClassVar[NotifyMode]

class ConversationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONVERSATION_TYPE_UNSPECIFIED: _ClassVar[ConversationType]
    CONVERSATION_TYPE_DIRECT: _ClassVar[ConversationType]
    CONVERSATION_TYPE_GROUP: _ClassVar[ConversationType]
AVAILABILITY_AVAILABLE: Availability
AVAILABILITY_AWAY: Availability
AVAILABILITY_UNAVAILABLE: Availability
NOTIFY_MODE_ALL: NotifyMode
NOTIFY_MODE_MENTIONS: NotifyMode
NOTIFY_MODE_NONE: NotifyMode
CONVERSATION_TYPE_UNSPECIFIED: ConversationType
CONVERSATION_TYPE_DIRECT: ConversationType
CONVERSATION_TYPE_GROUP: ConversationType

class UserStatus(_message.Message):
    __slots__ = ("id", "user_id", "availability", "message", "updated_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    user_id: str
    availability: Availability
    message: str
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., user_id: _Optional[str] = ..., availability: _Optional[_Union[Availability, str]] = ..., message: _Optional[str] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ConversationMember(_message.Message):
    __slots__ = ("id", "conversation_id", "user_id", "type", "participant_ids", "last_message_at", "last_message_preview", "last_message_author_id", "last_read_at", "created_at", "last_delivered_at", "description", "icon", "auto_add", "removed_user_ids", "favorite", "notify_mode", "last_mention_at", "title", "unread", "unread_messages", "photo_link")
    ID_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANT_IDS_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    LAST_READ_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_DELIVERED_AT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    AUTO_ADD_FIELD_NUMBER: _ClassVar[int]
    REMOVED_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    FAVORITE_FIELD_NUMBER: _ClassVar[int]
    NOTIFY_MODE_FIELD_NUMBER: _ClassVar[int]
    LAST_MENTION_AT_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    UNREAD_FIELD_NUMBER: _ClassVar[int]
    UNREAD_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    PHOTO_LINK_FIELD_NUMBER: _ClassVar[int]
    id: str
    conversation_id: str
    user_id: str
    type: ConversationType
    participant_ids: _containers.RepeatedScalarFieldContainer[str]
    last_message_at: _timestamp_pb2.Timestamp
    last_message_preview: str
    last_message_author_id: str
    last_read_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    last_delivered_at: _timestamp_pb2.Timestamp
    description: str
    icon: str
    auto_add: bool
    removed_user_ids: _containers.RepeatedScalarFieldContainer[str]
    favorite: bool
    notify_mode: NotifyMode
    last_mention_at: _timestamp_pb2.Timestamp
    title: str
    unread: bool
    unread_messages: int
    photo_link: str
    def __init__(self, id: _Optional[str] = ..., conversation_id: _Optional[str] = ..., user_id: _Optional[str] = ..., type: _Optional[_Union[ConversationType, str]] = ..., participant_ids: _Optional[_Iterable[str]] = ..., last_message_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_message_preview: _Optional[str] = ..., last_message_author_id: _Optional[str] = ..., last_read_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_delivered_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., description: _Optional[str] = ..., icon: _Optional[str] = ..., auto_add: _Optional[bool] = ..., removed_user_ids: _Optional[_Iterable[str]] = ..., favorite: _Optional[bool] = ..., notify_mode: _Optional[_Union[NotifyMode, str]] = ..., last_mention_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., title: _Optional[str] = ..., unread: _Optional[bool] = ..., unread_messages: _Optional[int] = ..., photo_link: _Optional[str] = ...) -> None: ...

class Attachment(_message.Message):
    __slots__ = ("file_id", "file_hash", "link", "name", "content_type", "size", "transcription")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_HASH_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    TRANSCRIPTION_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    file_hash: str
    link: str
    name: str
    content_type: str
    size: int
    transcription: str
    def __init__(self, file_id: _Optional[str] = ..., file_hash: _Optional[str] = ..., link: _Optional[str] = ..., name: _Optional[str] = ..., content_type: _Optional[str] = ..., size: _Optional[int] = ..., transcription: _Optional[str] = ...) -> None: ...

class AttachmentUpload(_message.Message):
    __slots__ = ("name", "base64_content", "content_type")
    NAME_FIELD_NUMBER: _ClassVar[int]
    BASE64_CONTENT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    name: str
    base64_content: str
    content_type: str
    def __init__(self, name: _Optional[str] = ..., base64_content: _Optional[str] = ..., content_type: _Optional[str] = ...) -> None: ...

class ReplyPreview(_message.Message):
    __slots__ = ("message_id", "author_name", "content")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    author_name: str
    content: str
    def __init__(self, message_id: _Optional[str] = ..., author_name: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...

class Message(_message.Message):
    __slots__ = ("id", "conversation_id", "author_id", "author_name", "content", "attachments", "reply_to_message_id", "reply_preview", "created_at", "author_avatar", "system", "edited_at", "deleted", "reactions", "mention_user_ids", "mention_all", "link_preview")
    ID_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    REPLY_TO_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    REPLY_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_AVATAR_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_FIELD_NUMBER: _ClassVar[int]
    EDITED_AT_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    MENTION_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    MENTION_ALL_FIELD_NUMBER: _ClassVar[int]
    LINK_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    id: str
    conversation_id: str
    author_id: str
    author_name: str
    content: str
    attachments: _containers.RepeatedCompositeFieldContainer[Attachment]
    reply_to_message_id: str
    reply_preview: ReplyPreview
    created_at: _timestamp_pb2.Timestamp
    author_avatar: str
    system: bool
    edited_at: _timestamp_pb2.Timestamp
    deleted: bool
    reactions: _containers.RepeatedCompositeFieldContainer[Reaction]
    mention_user_ids: _containers.RepeatedScalarFieldContainer[str]
    mention_all: bool
    link_preview: LinkPreview
    def __init__(self, id: _Optional[str] = ..., conversation_id: _Optional[str] = ..., author_id: _Optional[str] = ..., author_name: _Optional[str] = ..., content: _Optional[str] = ..., attachments: _Optional[_Iterable[_Union[Attachment, _Mapping]]] = ..., reply_to_message_id: _Optional[str] = ..., reply_preview: _Optional[_Union[ReplyPreview, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., author_avatar: _Optional[str] = ..., system: _Optional[bool] = ..., edited_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., deleted: _Optional[bool] = ..., reactions: _Optional[_Iterable[_Union[Reaction, _Mapping]]] = ..., mention_user_ids: _Optional[_Iterable[str]] = ..., mention_all: _Optional[bool] = ..., link_preview: _Optional[_Union[LinkPreview, _Mapping]] = ...) -> None: ...

class LinkPreview(_message.Message):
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

class Reaction(_message.Message):
    __slots__ = ("user_id", "user_name", "emoji")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    user_name: str
    emoji: str
    def __init__(self, user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., emoji: _Optional[str] = ...) -> None: ...

class MessageReceipt(_message.Message):
    __slots__ = ("id", "message_id", "conversation_id", "user_id", "delivered_at", "read_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_AT_FIELD_NUMBER: _ClassVar[int]
    READ_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    message_id: str
    conversation_id: str
    user_id: str
    delivered_at: _timestamp_pb2.Timestamp
    read_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., message_id: _Optional[str] = ..., conversation_id: _Optional[str] = ..., user_id: _Optional[str] = ..., delivered_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., read_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ParticipantMark(_message.Message):
    __slots__ = ("user_id", "joined_at", "delivered_at", "read_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    JOINED_AT_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_AT_FIELD_NUMBER: _ClassVar[int]
    READ_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    joined_at: _timestamp_pb2.Timestamp
    delivered_at: _timestamp_pb2.Timestamp
    read_at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., joined_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., delivered_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., read_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Contact(_message.Message):
    __slots__ = ("user_id", "name", "email", "avatar_link")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    AVATAR_LINK_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    name: str
    email: str
    avatar_link: str
    def __init__(self, user_id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., avatar_link: _Optional[str] = ...) -> None: ...

class ListContactsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListContactsResponse(_message.Message):
    __slots__ = ("contacts",)
    CONTACTS_FIELD_NUMBER: _ClassVar[int]
    contacts: _containers.RepeatedCompositeFieldContainer[Contact]
    def __init__(self, contacts: _Optional[_Iterable[_Union[Contact, _Mapping]]] = ...) -> None: ...

class ListConversationsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListConversationsResponse(_message.Message):
    __slots__ = ("conversations", "unread_count")
    CONVERSATIONS_FIELD_NUMBER: _ClassVar[int]
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    conversations: _containers.RepeatedCompositeFieldContainer[ConversationMember]
    unread_count: int
    def __init__(self, conversations: _Optional[_Iterable[_Union[ConversationMember, _Mapping]]] = ..., unread_count: _Optional[int] = ...) -> None: ...

class StartConversationRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    def __init__(self, user_id: _Optional[str] = ...) -> None: ...

class StartConversationResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: ConversationMember
    def __init__(self, conversation: _Optional[_Union[ConversationMember, _Mapping]] = ...) -> None: ...

class ListMessagesRequest(_message.Message):
    __slots__ = ("conversation_id", "skip", "page_size")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    SKIP_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    skip: int
    page_size: int
    def __init__(self, conversation_id: _Optional[str] = ..., skip: _Optional[int] = ..., page_size: _Optional[int] = ...) -> None: ...

class ListMessagesResponse(_message.Message):
    __slots__ = ("messages", "has_more", "participants")
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANTS_FIELD_NUMBER: _ClassVar[int]
    messages: _containers.RepeatedCompositeFieldContainer[Message]
    has_more: bool
    participants: _containers.RepeatedCompositeFieldContainer[ParticipantMark]
    def __init__(self, messages: _Optional[_Iterable[_Union[Message, _Mapping]]] = ..., has_more: _Optional[bool] = ..., participants: _Optional[_Iterable[_Union[ParticipantMark, _Mapping]]] = ...) -> None: ...

class SendMessageRequest(_message.Message):
    __slots__ = ("conversation_id", "content", "attachments", "reply_to_message_id", "mention_user_ids", "mention_all")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    REPLY_TO_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    MENTION_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    MENTION_ALL_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    content: str
    attachments: _containers.RepeatedCompositeFieldContainer[AttachmentUpload]
    reply_to_message_id: str
    mention_user_ids: _containers.RepeatedScalarFieldContainer[str]
    mention_all: bool
    def __init__(self, conversation_id: _Optional[str] = ..., content: _Optional[str] = ..., attachments: _Optional[_Iterable[_Union[AttachmentUpload, _Mapping]]] = ..., reply_to_message_id: _Optional[str] = ..., mention_user_ids: _Optional[_Iterable[str]] = ..., mention_all: _Optional[bool] = ...) -> None: ...

class SendMessageResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: Message
    def __init__(self, message: _Optional[_Union[Message, _Mapping]] = ...) -> None: ...

class EditMessageRequest(_message.Message):
    __slots__ = ("conversation_id", "message_id", "content")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    message_id: str
    content: str
    def __init__(self, conversation_id: _Optional[str] = ..., message_id: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...

class EditMessageResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: Message
    def __init__(self, message: _Optional[_Union[Message, _Mapping]] = ...) -> None: ...

class DeleteMessageRequest(_message.Message):
    __slots__ = ("conversation_id", "message_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    message_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., message_id: _Optional[str] = ...) -> None: ...

class DeleteMessageResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: Message
    def __init__(self, message: _Optional[_Union[Message, _Mapping]] = ...) -> None: ...

class ReactToMessageRequest(_message.Message):
    __slots__ = ("conversation_id", "message_id", "emoji")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    message_id: str
    emoji: str
    def __init__(self, conversation_id: _Optional[str] = ..., message_id: _Optional[str] = ..., emoji: _Optional[str] = ...) -> None: ...

class ReactToMessageResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: Message
    def __init__(self, message: _Optional[_Union[Message, _Mapping]] = ...) -> None: ...

class ListAttachmentLinksRequest(_message.Message):
    __slots__ = ("conversation_id", "file_ids")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, conversation_id: _Optional[str] = ..., file_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class AttachmentLink(_message.Message):
    __slots__ = ("file_id", "link", "header_name", "header_value")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    HEADER_NAME_FIELD_NUMBER: _ClassVar[int]
    HEADER_VALUE_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    link: str
    header_name: str
    header_value: str
    def __init__(self, file_id: _Optional[str] = ..., link: _Optional[str] = ..., header_name: _Optional[str] = ..., header_value: _Optional[str] = ...) -> None: ...

class ListAttachmentLinksResponse(_message.Message):
    __slots__ = ("links",)
    LINKS_FIELD_NUMBER: _ClassVar[int]
    links: _containers.RepeatedCompositeFieldContainer[AttachmentLink]
    def __init__(self, links: _Optional[_Iterable[_Union[AttachmentLink, _Mapping]]] = ...) -> None: ...

class TranscribeAudioRequest(_message.Message):
    __slots__ = ("conversation_id", "message_id", "file_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    message_id: str
    file_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., message_id: _Optional[str] = ..., file_id: _Optional[str] = ...) -> None: ...

class TranscribeAudioResponse(_message.Message):
    __slots__ = ("attachment",)
    ATTACHMENT_FIELD_NUMBER: _ClassVar[int]
    attachment: Attachment
    def __init__(self, attachment: _Optional[_Union[Attachment, _Mapping]] = ...) -> None: ...

class NotifyTypingRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class NotifyTypingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MarkReadRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class MarkReadResponse(_message.Message):
    __slots__ = ("unread_count",)
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    unread_count: int
    def __init__(self, unread_count: _Optional[int] = ...) -> None: ...

class MarkDeliveredRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class MarkDeliveredResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListMessageReceiptsRequest(_message.Message):
    __slots__ = ("conversation_id", "message_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    message_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., message_id: _Optional[str] = ...) -> None: ...

class ListMessageReceiptsResponse(_message.Message):
    __slots__ = ("receipts",)
    RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    receipts: _containers.RepeatedCompositeFieldContainer[MessageReceipt]
    def __init__(self, receipts: _Optional[_Iterable[_Union[MessageReceipt, _Mapping]]] = ...) -> None: ...

class CreateGroupRequest(_message.Message):
    __slots__ = ("name", "participant_ids", "description", "icon", "auto_add", "photo")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANT_IDS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    AUTO_ADD_FIELD_NUMBER: _ClassVar[int]
    PHOTO_FIELD_NUMBER: _ClassVar[int]
    name: str
    participant_ids: _containers.RepeatedScalarFieldContainer[str]
    description: str
    icon: str
    auto_add: bool
    photo: AttachmentUpload
    def __init__(self, name: _Optional[str] = ..., participant_ids: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., icon: _Optional[str] = ..., auto_add: _Optional[bool] = ..., photo: _Optional[_Union[AttachmentUpload, _Mapping]] = ...) -> None: ...

class UpdateGroupRequest(_message.Message):
    __slots__ = ("conversation_id", "name", "description", "icon", "auto_add", "photo", "remove_photo")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    AUTO_ADD_FIELD_NUMBER: _ClassVar[int]
    PHOTO_FIELD_NUMBER: _ClassVar[int]
    REMOVE_PHOTO_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    name: str
    description: str
    icon: str
    auto_add: bool
    photo: AttachmentUpload
    remove_photo: bool
    def __init__(self, conversation_id: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., icon: _Optional[str] = ..., auto_add: _Optional[bool] = ..., photo: _Optional[_Union[AttachmentUpload, _Mapping]] = ..., remove_photo: _Optional[bool] = ...) -> None: ...

class UpdateGroupResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: ConversationMember
    def __init__(self, conversation: _Optional[_Union[ConversationMember, _Mapping]] = ...) -> None: ...

class DeleteGroupRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class DeleteGroupResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetFavoriteRequest(_message.Message):
    __slots__ = ("conversation_id", "favorite")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    FAVORITE_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    favorite: bool
    def __init__(self, conversation_id: _Optional[str] = ..., favorite: _Optional[bool] = ...) -> None: ...

class SetFavoriteResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetNotifyModeRequest(_message.Message):
    __slots__ = ("conversation_id", "notify_mode")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    NOTIFY_MODE_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    notify_mode: NotifyMode
    def __init__(self, conversation_id: _Optional[str] = ..., notify_mode: _Optional[_Union[NotifyMode, str]] = ...) -> None: ...

class SetNotifyModeResponse(_message.Message):
    __slots__ = ("unread_count",)
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    unread_count: int
    def __init__(self, unread_count: _Optional[int] = ...) -> None: ...

class SearchMessagesRequest(_message.Message):
    __slots__ = ("query",)
    QUERY_FIELD_NUMBER: _ClassVar[int]
    query: str
    def __init__(self, query: _Optional[str] = ...) -> None: ...

class SearchMessagesResponse(_message.Message):
    __slots__ = ("messages",)
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    messages: _containers.RepeatedCompositeFieldContainer[Message]
    def __init__(self, messages: _Optional[_Iterable[_Union[Message, _Mapping]]] = ...) -> None: ...

class GetPresenceRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPresenceResponse(_message.Message):
    __slots__ = ("online", "statuses")
    ONLINE_FIELD_NUMBER: _ClassVar[int]
    STATUSES_FIELD_NUMBER: _ClassVar[int]
    online: _containers.RepeatedCompositeFieldContainer[OnlineUser]
    statuses: _containers.RepeatedCompositeFieldContainer[UserStatus]
    def __init__(self, online: _Optional[_Iterable[_Union[OnlineUser, _Mapping]]] = ..., statuses: _Optional[_Iterable[_Union[UserStatus, _Mapping]]] = ...) -> None: ...

class OnlineUser(_message.Message):
    __slots__ = ("user_id", "connections")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    connections: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, user_id: _Optional[str] = ..., connections: _Optional[_Iterable[str]] = ...) -> None: ...

class SetMyStatusRequest(_message.Message):
    __slots__ = ("availability", "message")
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    availability: Availability
    message: str
    def __init__(self, availability: _Optional[_Union[Availability, str]] = ..., message: _Optional[str] = ...) -> None: ...

class SetMyStatusResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: UserStatus
    def __init__(self, status: _Optional[_Union[UserStatus, _Mapping]] = ...) -> None: ...

class CreateGroupResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: ConversationMember
    def __init__(self, conversation: _Optional[_Union[ConversationMember, _Mapping]] = ...) -> None: ...

class AddGroupParticipantsRequest(_message.Message):
    __slots__ = ("conversation_id", "user_ids")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    USER_IDS_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    user_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, conversation_id: _Optional[str] = ..., user_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class AddGroupParticipantsResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: ConversationMember
    def __init__(self, conversation: _Optional[_Union[ConversationMember, _Mapping]] = ...) -> None: ...

class RemoveGroupParticipantRequest(_message.Message):
    __slots__ = ("conversation_id", "user_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    user_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class RemoveGroupParticipantResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
