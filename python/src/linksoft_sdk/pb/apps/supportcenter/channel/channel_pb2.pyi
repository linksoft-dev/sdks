from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.message import message_pb2 as _message_pb2
from linksoft_sdk.pb.apps.supportcenter.widgetconfig import widget_config_pb2 as _widget_config_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ChannelNoticeMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHANNEL_NOTICE_MODE_UNSPECIFIED: _ClassVar[ChannelNoticeMode]
    CHANNEL_NOTICE_MODE_ENABLED: _ClassVar[ChannelNoticeMode]
    CHANNEL_NOTICE_MODE_DISABLED: _ClassVar[ChannelNoticeMode]
CHANNEL_NOTICE_MODE_UNSPECIFIED: ChannelNoticeMode
CHANNEL_NOTICE_MODE_ENABLED: ChannelNoticeMode
CHANNEL_NOTICE_MODE_DISABLED: ChannelNoticeMode

class SupportChannel(_message.Message):
    __slots__ = ("id", "name", "type", "integration_id", "integration_name", "widget_config_id", "department_id", "department_name", "operator_ids", "active", "basic_fields", "bot_policy", "inbound_address", "auto_reply", "resolved_notice", "csat", "ai_learning", "device_reply_user_id", "whatsapp_link")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_NAME_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_NAME_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_IDS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    BOT_POLICY_FIELD_NUMBER: _ClassVar[int]
    INBOUND_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    AUTO_REPLY_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_NOTICE_FIELD_NUMBER: _ClassVar[int]
    CSAT_FIELD_NUMBER: _ClassVar[int]
    AI_LEARNING_FIELD_NUMBER: _ClassVar[int]
    DEVICE_REPLY_USER_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_LINK_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    type: _message_pb2.Channel
    integration_id: str
    integration_name: str
    widget_config_id: str
    department_id: str
    department_name: str
    operator_ids: _containers.RepeatedScalarFieldContainer[str]
    active: bool
    basic_fields: _metadata_pb2.BasicFields
    bot_policy: _widget_config_pb2.BotPolicy
    inbound_address: str
    auto_reply: ChannelAutoReply
    resolved_notice: ChannelNoticeMode
    csat: ChannelNoticeMode
    ai_learning: ChannelNoticeMode
    device_reply_user_id: str
    whatsapp_link: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., type: _Optional[_Union[_message_pb2.Channel, str]] = ..., integration_id: _Optional[str] = ..., integration_name: _Optional[str] = ..., widget_config_id: _Optional[str] = ..., department_id: _Optional[str] = ..., department_name: _Optional[str] = ..., operator_ids: _Optional[_Iterable[str]] = ..., active: _Optional[bool] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., bot_policy: _Optional[_Union[_widget_config_pb2.BotPolicy, _Mapping]] = ..., inbound_address: _Optional[str] = ..., auto_reply: _Optional[_Union[ChannelAutoReply, _Mapping]] = ..., resolved_notice: _Optional[_Union[ChannelNoticeMode, str]] = ..., csat: _Optional[_Union[ChannelNoticeMode, str]] = ..., ai_learning: _Optional[_Union[ChannelNoticeMode, str]] = ..., device_reply_user_id: _Optional[str] = ..., whatsapp_link: _Optional[str] = ...) -> None: ...

class ChannelAutoReply(_message.Message):
    __slots__ = ("enabled", "auto_reply_id")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    AUTO_REPLY_ID_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    auto_reply_id: str
    def __init__(self, enabled: _Optional[bool] = ..., auto_reply_id: _Optional[str] = ...) -> None: ...

class CreateSupportChannelRequest(_message.Message):
    __slots__ = ("support_channel",)
    SUPPORT_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    support_channel: SupportChannel
    def __init__(self, support_channel: _Optional[_Union[SupportChannel, _Mapping]] = ...) -> None: ...

class CreateSupportChannelResponse(_message.Message):
    __slots__ = ("support_channel",)
    SUPPORT_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    support_channel: SupportChannel
    def __init__(self, support_channel: _Optional[_Union[SupportChannel, _Mapping]] = ...) -> None: ...

class UpdateSupportChannelRequest(_message.Message):
    __slots__ = ("id", "support_channel", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    SUPPORT_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    support_channel: SupportChannel
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., support_channel: _Optional[_Union[SupportChannel, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateSupportChannelResponse(_message.Message):
    __slots__ = ("support_channel",)
    SUPPORT_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    support_channel: SupportChannel
    def __init__(self, support_channel: _Optional[_Union[SupportChannel, _Mapping]] = ...) -> None: ...

class DeleteSupportChannelRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteSupportChannelResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetSupportChannelRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetSupportChannelResponse(_message.Message):
    __slots__ = ("support_channel",)
    SUPPORT_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    support_channel: SupportChannel
    def __init__(self, support_channel: _Optional[_Union[SupportChannel, _Mapping]] = ...) -> None: ...

class ListSupportChannelRequest(_message.Message):
    __slots__ = ("ids", "type", "only_active", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ONLY_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    type: _message_pb2.Channel
    only_active: bool
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., type: _Optional[_Union[_message_pb2.Channel, str]] = ..., only_active: _Optional[bool] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListSupportChannelResponse(_message.Message):
    __slots__ = ("supportChannelList", "next_page_token")
    SUPPORTCHANNELLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    supportChannelList: _containers.RepeatedCompositeFieldContainer[SupportChannel]
    next_page_token: str
    def __init__(self, supportChannelList: _Optional[_Iterable[_Union[SupportChannel, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
