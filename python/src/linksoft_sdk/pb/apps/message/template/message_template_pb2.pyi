import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.message import message_pb2 as _message_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MessageTemplate(_message.Message):
    __slots__ = ("id", "basic_fields", "event_type", "channel", "name", "description", "subject", "content", "system_default", "is_default", "event_type_name", "category", "category_priority", "integration_id", "whatsapp_official")
    ID_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    IS_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_NAME_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_PRIORITY_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_OFFICIAL_FIELD_NUMBER: _ClassVar[int]
    id: str
    basic_fields: _metadata_pb2.BasicFields
    event_type: str
    channel: _message_pb2.Channel
    name: str
    description: str
    subject: str
    content: str
    system_default: bool
    is_default: bool
    event_type_name: str
    category: str
    category_priority: int
    integration_id: str
    whatsapp_official: WhatsAppOfficial
    def __init__(self, id: _Optional[str] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., event_type: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., subject: _Optional[str] = ..., content: _Optional[str] = ..., system_default: _Optional[bool] = ..., is_default: _Optional[bool] = ..., event_type_name: _Optional[str] = ..., category: _Optional[str] = ..., category_priority: _Optional[int] = ..., integration_id: _Optional[str] = ..., whatsapp_official: _Optional[_Union[WhatsAppOfficial, _Mapping]] = ...) -> None: ...

class WhatsAppOfficial(_message.Message):
    __slots__ = ("integration_id", "name", "language", "category", "header", "footer", "buttons", "status", "rejected_reason", "meta_id", "synced_at", "body_params", "approved", "header_image_url")
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    HEADER_FIELD_NUMBER: _ClassVar[int]
    FOOTER_FIELD_NUMBER: _ClassVar[int]
    BUTTONS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REJECTED_REASON_FIELD_NUMBER: _ClassVar[int]
    META_ID_FIELD_NUMBER: _ClassVar[int]
    SYNCED_AT_FIELD_NUMBER: _ClassVar[int]
    BODY_PARAMS_FIELD_NUMBER: _ClassVar[int]
    APPROVED_FIELD_NUMBER: _ClassVar[int]
    HEADER_IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    integration_id: str
    name: str
    language: str
    category: str
    header: str
    footer: str
    buttons: _containers.RepeatedCompositeFieldContainer[WhatsAppOfficialButton]
    status: str
    rejected_reason: str
    meta_id: str
    synced_at: _timestamp_pb2.Timestamp
    body_params: _containers.RepeatedScalarFieldContainer[str]
    approved: WhatsAppOfficial
    header_image_url: str
    def __init__(self, integration_id: _Optional[str] = ..., name: _Optional[str] = ..., language: _Optional[str] = ..., category: _Optional[str] = ..., header: _Optional[str] = ..., footer: _Optional[str] = ..., buttons: _Optional[_Iterable[_Union[WhatsAppOfficialButton, _Mapping]]] = ..., status: _Optional[str] = ..., rejected_reason: _Optional[str] = ..., meta_id: _Optional[str] = ..., synced_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., body_params: _Optional[_Iterable[str]] = ..., approved: _Optional[_Union[WhatsAppOfficial, _Mapping]] = ..., header_image_url: _Optional[str] = ...) -> None: ...

class WhatsAppOfficialButton(_message.Message):
    __slots__ = ("type", "text", "url", "url_base")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    URL_BASE_FIELD_NUMBER: _ClassVar[int]
    type: str
    text: str
    url: str
    url_base: str
    def __init__(self, type: _Optional[str] = ..., text: _Optional[str] = ..., url: _Optional[str] = ..., url_base: _Optional[str] = ...) -> None: ...

class TemplateVariable(_message.Message):
    __slots__ = ("expression", "description")
    EXPRESSION_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    expression: str
    description: str
    def __init__(self, expression: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class EventType(_message.Message):
    __slots__ = ("key", "name", "category", "category_priority", "channels", "variables")
    KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_PRIORITY_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    VARIABLES_FIELD_NUMBER: _ClassVar[int]
    key: str
    name: str
    category: str
    category_priority: int
    channels: _containers.RepeatedScalarFieldContainer[_message_pb2.Channel]
    variables: _containers.RepeatedCompositeFieldContainer[TemplateVariable]
    def __init__(self, key: _Optional[str] = ..., name: _Optional[str] = ..., category: _Optional[str] = ..., category_priority: _Optional[int] = ..., channels: _Optional[_Iterable[_Union[_message_pb2.Channel, str]]] = ..., variables: _Optional[_Iterable[_Union[TemplateVariable, _Mapping]]] = ...) -> None: ...

class CreateMessageTemplateRequest(_message.Message):
    __slots__ = ("message_template",)
    MESSAGE_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    message_template: MessageTemplate
    def __init__(self, message_template: _Optional[_Union[MessageTemplate, _Mapping]] = ...) -> None: ...

class CreateMessageTemplateResponse(_message.Message):
    __slots__ = ("message_template",)
    MESSAGE_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    message_template: MessageTemplate
    def __init__(self, message_template: _Optional[_Union[MessageTemplate, _Mapping]] = ...) -> None: ...

class UpdateMessageTemplateRequest(_message.Message):
    __slots__ = ("id", "message_template", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    message_template: MessageTemplate
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., message_template: _Optional[_Union[MessageTemplate, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateMessageTemplateResponse(_message.Message):
    __slots__ = ("message_template",)
    MESSAGE_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    message_template: MessageTemplate
    def __init__(self, message_template: _Optional[_Union[MessageTemplate, _Mapping]] = ...) -> None: ...

class DeleteMessageTemplateRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteMessageTemplateResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetMessageTemplateRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetMessageTemplateResponse(_message.Message):
    __slots__ = ("message_template",)
    MESSAGE_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    message_template: MessageTemplate
    def __init__(self, message_template: _Optional[_Union[MessageTemplate, _Mapping]] = ...) -> None: ...

class ListMessageTemplateRequest(_message.Message):
    __slots__ = ("ids", "event_type", "channel", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    event_type: str
    channel: _message_pb2.Channel
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., event_type: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListMessageTemplateResponse(_message.Message):
    __slots__ = ("messageTemplateList",)
    MESSAGETEMPLATELIST_FIELD_NUMBER: _ClassVar[int]
    messageTemplateList: _containers.RepeatedCompositeFieldContainer[MessageTemplate]
    def __init__(self, messageTemplateList: _Optional[_Iterable[_Union[MessageTemplate, _Mapping]]] = ...) -> None: ...

class SetDefaultRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class SetDefaultResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: str
    def __init__(self, result: _Optional[str] = ...) -> None: ...

class SetIntegrationRequest(_message.Message):
    __slots__ = ("event_type", "channel", "integration_id")
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    event_type: str
    channel: _message_pb2.Channel
    integration_id: str
    def __init__(self, event_type: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., integration_id: _Optional[str] = ...) -> None: ...

class SetIntegrationResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: str
    def __init__(self, result: _Optional[str] = ...) -> None: ...

class PreviewRequest(_message.Message):
    __slots__ = ("id", "event_type", "channel", "subject", "content")
    ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    id: str
    event_type: str
    channel: _message_pb2.Channel
    subject: str
    content: str
    def __init__(self, id: _Optional[str] = ..., event_type: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., subject: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...

class PreviewResponse(_message.Message):
    __slots__ = ("channel", "subject", "html", "text")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    HTML_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    channel: _message_pb2.Channel
    subject: str
    html: str
    text: str
    def __init__(self, channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., subject: _Optional[str] = ..., html: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class ListEventTypesRequest(_message.Message):
    __slots__ = ("channel",)
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    channel: _message_pb2.Channel
    def __init__(self, channel: _Optional[_Union[_message_pb2.Channel, str]] = ...) -> None: ...

class ListEventTypesResponse(_message.Message):
    __slots__ = ("eventTypeList",)
    EVENTTYPELIST_FIELD_NUMBER: _ClassVar[int]
    eventTypeList: _containers.RepeatedCompositeFieldContainer[EventType]
    def __init__(self, eventTypeList: _Optional[_Iterable[_Union[EventType, _Mapping]]] = ...) -> None: ...

class SyncWhatsAppOfficialRequest(_message.Message):
    __slots__ = ("ids",)
    IDS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, ids: _Optional[_Iterable[str]] = ...) -> None: ...

class SyncWhatsAppOfficialResponse(_message.Message):
    __slots__ = ("messageTemplateList",)
    MESSAGETEMPLATELIST_FIELD_NUMBER: _ClassVar[int]
    messageTemplateList: _containers.RepeatedCompositeFieldContainer[MessageTemplate]
    def __init__(self, messageTemplateList: _Optional[_Iterable[_Union[MessageTemplate, _Mapping]]] = ...) -> None: ...

class SubmitWhatsAppOfficialRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class SubmitWhatsAppOfficialResponse(_message.Message):
    __slots__ = ("message_template",)
    MESSAGE_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    message_template: MessageTemplate
    def __init__(self, message_template: _Optional[_Union[MessageTemplate, _Mapping]] = ...) -> None: ...

class ImportWhatsAppOfficialRequest(_message.Message):
    __slots__ = ("event_type", "integration_id", "meta_id", "body_params", "button_params")
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    META_ID_FIELD_NUMBER: _ClassVar[int]
    BODY_PARAMS_FIELD_NUMBER: _ClassVar[int]
    BUTTON_PARAMS_FIELD_NUMBER: _ClassVar[int]
    event_type: str
    integration_id: str
    meta_id: str
    body_params: _containers.RepeatedScalarFieldContainer[str]
    button_params: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, event_type: _Optional[str] = ..., integration_id: _Optional[str] = ..., meta_id: _Optional[str] = ..., body_params: _Optional[_Iterable[str]] = ..., button_params: _Optional[_Iterable[str]] = ...) -> None: ...

class ImportWhatsAppOfficialResponse(_message.Message):
    __slots__ = ("message_template",)
    MESSAGE_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    message_template: MessageTemplate
    def __init__(self, message_template: _Optional[_Union[MessageTemplate, _Mapping]] = ...) -> None: ...

class SendTestRequest(_message.Message):
    __slots__ = ("id", "message_template", "to", "integration_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    message_template: MessageTemplate
    to: str
    integration_id: str
    def __init__(self, id: _Optional[str] = ..., message_template: _Optional[_Union[MessageTemplate, _Mapping]] = ..., to: _Optional[str] = ..., integration_id: _Optional[str] = ...) -> None: ...

class SendTestResponse(_message.Message):
    __slots__ = ("message_id",)
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    def __init__(self, message_id: _Optional[str] = ...) -> None: ...
