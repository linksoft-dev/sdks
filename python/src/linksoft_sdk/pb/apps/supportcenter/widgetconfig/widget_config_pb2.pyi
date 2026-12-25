from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.message import message_pb2 as _message_pb2
from linksoft_sdk.pb.apps.integrations import integrations_pb2 as _integrations_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class WidgetPosition(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WIDGET_POSITION_UNSPECIFIED: _ClassVar[WidgetPosition]
    WIDGET_POSITION_BOTTOM_RIGHT: _ClassVar[WidgetPosition]
    WIDGET_POSITION_BOTTOM_LEFT: _ClassVar[WidgetPosition]

class WidgetStyle(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WIDGET_STYLE_UNSPECIFIED: _ClassVar[WidgetStyle]
    WIDGET_STYLE_BAR: _ClassVar[WidgetStyle]
    WIDGET_STYLE_BUBBLE: _ClassVar[WidgetStyle]

class WidgetAutoOpenOnMessage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WIDGET_AUTO_OPEN_ON_MESSAGE_NEVER: _ClassVar[WidgetAutoOpenOnMessage]
    WIDGET_AUTO_OPEN_ON_MESSAGE_DESKTOP: _ClassVar[WidgetAutoOpenOnMessage]
    WIDGET_AUTO_OPEN_ON_MESSAGE_ALL: _ClassVar[WidgetAutoOpenOnMessage]

class WidgetSize(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WIDGET_SIZE_UNSPECIFIED: _ClassVar[WidgetSize]
    WIDGET_SIZE_COMPACT: _ClassVar[WidgetSize]
    WIDGET_SIZE_MEDIUM: _ClassVar[WidgetSize]
    WIDGET_SIZE_LARGE: _ClassVar[WidgetSize]

class TextColorMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TEXT_COLOR_MODE_UNSPECIFIED: _ClassVar[TextColorMode]
    TEXT_COLOR_MODE_LIGHT: _ClassVar[TextColorMode]
    TEXT_COLOR_MODE_DARK: _ClassVar[TextColorMode]

class BotActivationMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BOT_ACTIVATION_MODE_UNSPECIFIED: _ClassVar[BotActivationMode]
    BOT_ACTIVATION_MODE_ALWAYS: _ClassVar[BotActivationMode]
    BOT_ACTIVATION_MODE_OUTSIDE_BUSINESS_HOURS: _ClassVar[BotActivationMode]
    BOT_ACTIVATION_MODE_NO_OPERATOR_AVAILABLE: _ClassVar[BotActivationMode]
    BOT_ACTIVATION_MODE_FALLBACK_AFTER_TIMEOUT: _ClassVar[BotActivationMode]
WIDGET_POSITION_UNSPECIFIED: WidgetPosition
WIDGET_POSITION_BOTTOM_RIGHT: WidgetPosition
WIDGET_POSITION_BOTTOM_LEFT: WidgetPosition
WIDGET_STYLE_UNSPECIFIED: WidgetStyle
WIDGET_STYLE_BAR: WidgetStyle
WIDGET_STYLE_BUBBLE: WidgetStyle
WIDGET_AUTO_OPEN_ON_MESSAGE_NEVER: WidgetAutoOpenOnMessage
WIDGET_AUTO_OPEN_ON_MESSAGE_DESKTOP: WidgetAutoOpenOnMessage
WIDGET_AUTO_OPEN_ON_MESSAGE_ALL: WidgetAutoOpenOnMessage
WIDGET_SIZE_UNSPECIFIED: WidgetSize
WIDGET_SIZE_COMPACT: WidgetSize
WIDGET_SIZE_MEDIUM: WidgetSize
WIDGET_SIZE_LARGE: WidgetSize
TEXT_COLOR_MODE_UNSPECIFIED: TextColorMode
TEXT_COLOR_MODE_LIGHT: TextColorMode
TEXT_COLOR_MODE_DARK: TextColorMode
BOT_ACTIVATION_MODE_UNSPECIFIED: BotActivationMode
BOT_ACTIVATION_MODE_ALWAYS: BotActivationMode
BOT_ACTIVATION_MODE_OUTSIDE_BUSINESS_HOURS: BotActivationMode
BOT_ACTIVATION_MODE_NO_OPERATOR_AVAILABLE: BotActivationMode
BOT_ACTIVATION_MODE_FALLBACK_AFTER_TIMEOUT: BotActivationMode

class PreChatField(_message.Message):
    __slots__ = ("label", "field_type", "required", "options", "placeholder")
    LABEL_FIELD_NUMBER: _ClassVar[int]
    FIELD_TYPE_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    PLACEHOLDER_FIELD_NUMBER: _ClassVar[int]
    label: str
    field_type: str
    required: bool
    options: _containers.RepeatedScalarFieldContainer[str]
    placeholder: str
    def __init__(self, label: _Optional[str] = ..., field_type: _Optional[str] = ..., required: _Optional[bool] = ..., options: _Optional[_Iterable[str]] = ..., placeholder: _Optional[str] = ...) -> None: ...

class WidgetConfig(_message.Message):
    __slots__ = ("id", "name", "primary_color", "secondary_color", "position", "style", "font_family", "font_size", "text_color_mode", "mobile_position", "mobile_style", "welcome_message", "offline_message", "company_name", "logo_url", "header_title", "header_subtitle", "hide_operator_names", "show_operator_photos", "enabled_channels", "channel_links", "show_kb_search", "kb_categories", "kb_search_placeholder", "recent_conversations_count", "require_name", "require_email", "require_phone", "custom_pre_chat_fields", "pre_chat_message", "auto_open_delay_seconds", "proactive_message", "proactive_delay_seconds", "hide_when_offline", "sound_enabled", "show_branding", "custom_css", "launcher_icon_url", "launcher_text", "basic_fields", "bot_policy", "allow_visitor_attachments", "omni_channels", "pre_chat_buttons", "language", "welcome_title", "reply_time_text", "size", "origin_icon", "allow_maximize", "allow_drag", "allowed_domains", "hidden_pages", "hide_typing_preview", "show_in_own_system", "auto_open_on_message", "ignore_background_tabs", "allow_video_calls")
    class ChannelLinksEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_COLOR_FIELD_NUMBER: _ClassVar[int]
    SECONDARY_COLOR_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    FONT_FAMILY_FIELD_NUMBER: _ClassVar[int]
    FONT_SIZE_FIELD_NUMBER: _ClassVar[int]
    TEXT_COLOR_MODE_FIELD_NUMBER: _ClassVar[int]
    MOBILE_POSITION_FIELD_NUMBER: _ClassVar[int]
    MOBILE_STYLE_FIELD_NUMBER: _ClassVar[int]
    WELCOME_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    OFFLINE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    COMPANY_NAME_FIELD_NUMBER: _ClassVar[int]
    LOGO_URL_FIELD_NUMBER: _ClassVar[int]
    HEADER_TITLE_FIELD_NUMBER: _ClassVar[int]
    HEADER_SUBTITLE_FIELD_NUMBER: _ClassVar[int]
    HIDE_OPERATOR_NAMES_FIELD_NUMBER: _ClassVar[int]
    SHOW_OPERATOR_PHOTOS_FIELD_NUMBER: _ClassVar[int]
    ENABLED_CHANNELS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_LINKS_FIELD_NUMBER: _ClassVar[int]
    SHOW_KB_SEARCH_FIELD_NUMBER: _ClassVar[int]
    KB_CATEGORIES_FIELD_NUMBER: _ClassVar[int]
    KB_SEARCH_PLACEHOLDER_FIELD_NUMBER: _ClassVar[int]
    RECENT_CONVERSATIONS_COUNT_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_NAME_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_PHONE_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_PRE_CHAT_FIELDS_FIELD_NUMBER: _ClassVar[int]
    PRE_CHAT_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    AUTO_OPEN_DELAY_SECONDS_FIELD_NUMBER: _ClassVar[int]
    PROACTIVE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    PROACTIVE_DELAY_SECONDS_FIELD_NUMBER: _ClassVar[int]
    HIDE_WHEN_OFFLINE_FIELD_NUMBER: _ClassVar[int]
    SOUND_ENABLED_FIELD_NUMBER: _ClassVar[int]
    SHOW_BRANDING_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_CSS_FIELD_NUMBER: _ClassVar[int]
    LAUNCHER_ICON_URL_FIELD_NUMBER: _ClassVar[int]
    LAUNCHER_TEXT_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    BOT_POLICY_FIELD_NUMBER: _ClassVar[int]
    ALLOW_VISITOR_ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    OMNI_CHANNELS_FIELD_NUMBER: _ClassVar[int]
    PRE_CHAT_BUTTONS_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    WELCOME_TITLE_FIELD_NUMBER: _ClassVar[int]
    REPLY_TIME_TEXT_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_ICON_FIELD_NUMBER: _ClassVar[int]
    ALLOW_MAXIMIZE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DRAG_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_DOMAINS_FIELD_NUMBER: _ClassVar[int]
    HIDDEN_PAGES_FIELD_NUMBER: _ClassVar[int]
    HIDE_TYPING_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    SHOW_IN_OWN_SYSTEM_FIELD_NUMBER: _ClassVar[int]
    AUTO_OPEN_ON_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    IGNORE_BACKGROUND_TABS_FIELD_NUMBER: _ClassVar[int]
    ALLOW_VIDEO_CALLS_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    primary_color: str
    secondary_color: str
    position: WidgetPosition
    style: WidgetStyle
    font_family: str
    font_size: int
    text_color_mode: TextColorMode
    mobile_position: WidgetPosition
    mobile_style: WidgetStyle
    welcome_message: str
    offline_message: str
    company_name: str
    logo_url: str
    header_title: str
    header_subtitle: str
    hide_operator_names: bool
    show_operator_photos: bool
    enabled_channels: _containers.RepeatedScalarFieldContainer[_integrations_pb2.Channel]
    channel_links: _containers.ScalarMap[str, str]
    show_kb_search: bool
    kb_categories: _containers.RepeatedScalarFieldContainer[str]
    kb_search_placeholder: str
    recent_conversations_count: int
    require_name: bool
    require_email: bool
    require_phone: bool
    custom_pre_chat_fields: _containers.RepeatedCompositeFieldContainer[PreChatField]
    pre_chat_message: str
    auto_open_delay_seconds: int
    proactive_message: str
    proactive_delay_seconds: int
    hide_when_offline: bool
    sound_enabled: bool
    show_branding: bool
    custom_css: str
    launcher_icon_url: str
    launcher_text: str
    basic_fields: _metadata_pb2.BasicFields
    bot_policy: BotPolicy
    allow_visitor_attachments: bool
    omni_channels: _containers.RepeatedCompositeFieldContainer[OmniChannelOption]
    pre_chat_buttons: _containers.RepeatedScalarFieldContainer[str]
    language: str
    welcome_title: str
    reply_time_text: str
    size: WidgetSize
    origin_icon: str
    allow_maximize: bool
    allow_drag: bool
    allowed_domains: _containers.RepeatedScalarFieldContainer[str]
    hidden_pages: _containers.RepeatedScalarFieldContainer[str]
    hide_typing_preview: bool
    show_in_own_system: bool
    auto_open_on_message: WidgetAutoOpenOnMessage
    ignore_background_tabs: bool
    allow_video_calls: bool
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., primary_color: _Optional[str] = ..., secondary_color: _Optional[str] = ..., position: _Optional[_Union[WidgetPosition, str]] = ..., style: _Optional[_Union[WidgetStyle, str]] = ..., font_family: _Optional[str] = ..., font_size: _Optional[int] = ..., text_color_mode: _Optional[_Union[TextColorMode, str]] = ..., mobile_position: _Optional[_Union[WidgetPosition, str]] = ..., mobile_style: _Optional[_Union[WidgetStyle, str]] = ..., welcome_message: _Optional[str] = ..., offline_message: _Optional[str] = ..., company_name: _Optional[str] = ..., logo_url: _Optional[str] = ..., header_title: _Optional[str] = ..., header_subtitle: _Optional[str] = ..., hide_operator_names: _Optional[bool] = ..., show_operator_photos: _Optional[bool] = ..., enabled_channels: _Optional[_Iterable[_Union[_integrations_pb2.Channel, str]]] = ..., channel_links: _Optional[_Mapping[str, str]] = ..., show_kb_search: _Optional[bool] = ..., kb_categories: _Optional[_Iterable[str]] = ..., kb_search_placeholder: _Optional[str] = ..., recent_conversations_count: _Optional[int] = ..., require_name: _Optional[bool] = ..., require_email: _Optional[bool] = ..., require_phone: _Optional[bool] = ..., custom_pre_chat_fields: _Optional[_Iterable[_Union[PreChatField, _Mapping]]] = ..., pre_chat_message: _Optional[str] = ..., auto_open_delay_seconds: _Optional[int] = ..., proactive_message: _Optional[str] = ..., proactive_delay_seconds: _Optional[int] = ..., hide_when_offline: _Optional[bool] = ..., sound_enabled: _Optional[bool] = ..., show_branding: _Optional[bool] = ..., custom_css: _Optional[str] = ..., launcher_icon_url: _Optional[str] = ..., launcher_text: _Optional[str] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., bot_policy: _Optional[_Union[BotPolicy, _Mapping]] = ..., allow_visitor_attachments: _Optional[bool] = ..., omni_channels: _Optional[_Iterable[_Union[OmniChannelOption, _Mapping]]] = ..., pre_chat_buttons: _Optional[_Iterable[str]] = ..., language: _Optional[str] = ..., welcome_title: _Optional[str] = ..., reply_time_text: _Optional[str] = ..., size: _Optional[_Union[WidgetSize, str]] = ..., origin_icon: _Optional[str] = ..., allow_maximize: _Optional[bool] = ..., allow_drag: _Optional[bool] = ..., allowed_domains: _Optional[_Iterable[str]] = ..., hidden_pages: _Optional[_Iterable[str]] = ..., hide_typing_preview: _Optional[bool] = ..., show_in_own_system: _Optional[bool] = ..., auto_open_on_message: _Optional[_Union[WidgetAutoOpenOnMessage, str]] = ..., ignore_background_tabs: _Optional[bool] = ..., allow_video_calls: _Optional[bool] = ...) -> None: ...

class OmniChannelOption(_message.Message):
    __slots__ = ("channel", "value", "enabled")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    channel: _message_pb2.Channel
    value: str
    enabled: bool
    def __init__(self, channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., value: _Optional[str] = ..., enabled: _Optional[bool] = ...) -> None: ...

class BotPolicy(_message.Message):
    __slots__ = ("enabled", "agent_id", "activation_mode", "wait_timeout_seconds", "department_ids", "max_messages_per_case", "max_tokens_per_execution", "handoff_keywords", "suggest_replies", "ai_integration_id", "auto_title", "suggest_reply_delay_seconds")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    ACTIVATION_MODE_FIELD_NUMBER: _ClassVar[int]
    WAIT_TIMEOUT_SECONDS_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    MAX_MESSAGES_PER_CASE_FIELD_NUMBER: _ClassVar[int]
    MAX_TOKENS_PER_EXECUTION_FIELD_NUMBER: _ClassVar[int]
    HANDOFF_KEYWORDS_FIELD_NUMBER: _ClassVar[int]
    SUGGEST_REPLIES_FIELD_NUMBER: _ClassVar[int]
    AI_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    AUTO_TITLE_FIELD_NUMBER: _ClassVar[int]
    SUGGEST_REPLY_DELAY_SECONDS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    agent_id: str
    activation_mode: BotActivationMode
    wait_timeout_seconds: int
    department_ids: _containers.RepeatedScalarFieldContainer[str]
    max_messages_per_case: int
    max_tokens_per_execution: int
    handoff_keywords: _containers.RepeatedScalarFieldContainer[str]
    suggest_replies: bool
    ai_integration_id: str
    auto_title: bool
    suggest_reply_delay_seconds: int
    def __init__(self, enabled: _Optional[bool] = ..., agent_id: _Optional[str] = ..., activation_mode: _Optional[_Union[BotActivationMode, str]] = ..., wait_timeout_seconds: _Optional[int] = ..., department_ids: _Optional[_Iterable[str]] = ..., max_messages_per_case: _Optional[int] = ..., max_tokens_per_execution: _Optional[int] = ..., handoff_keywords: _Optional[_Iterable[str]] = ..., suggest_replies: _Optional[bool] = ..., ai_integration_id: _Optional[str] = ..., auto_title: _Optional[bool] = ..., suggest_reply_delay_seconds: _Optional[int] = ...) -> None: ...

class CreateWidgetConfigRequest(_message.Message):
    __slots__ = ("widget_config",)
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    widget_config: WidgetConfig
    def __init__(self, widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ...) -> None: ...

class CreateWidgetConfigResponse(_message.Message):
    __slots__ = ("widget_config",)
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    widget_config: WidgetConfig
    def __init__(self, widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ...) -> None: ...

class GetWidgetConfigRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetWidgetConfigResponse(_message.Message):
    __slots__ = ("widget_config",)
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    widget_config: WidgetConfig
    def __init__(self, widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ...) -> None: ...

class ListWidgetConfigRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListWidgetConfigResponse(_message.Message):
    __slots__ = ("widgetConfigList", "next_page_token")
    WIDGETCONFIGLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    widgetConfigList: _containers.RepeatedCompositeFieldContainer[WidgetConfig]
    next_page_token: str
    def __init__(self, widgetConfigList: _Optional[_Iterable[_Union[WidgetConfig, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class UpdateWidgetConfigRequest(_message.Message):
    __slots__ = ("id", "widget_config", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    widget_config: WidgetConfig
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateWidgetConfigResponse(_message.Message):
    __slots__ = ("widget_config",)
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    widget_config: WidgetConfig
    def __init__(self, widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ...) -> None: ...

class DeleteWidgetConfigRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteWidgetConfigResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetPublicWidgetConfigRequest(_message.Message):
    __slots__ = ("widget_id",)
    WIDGET_ID_FIELD_NUMBER: _ClassVar[int]
    widget_id: str
    def __init__(self, widget_id: _Optional[str] = ...) -> None: ...

class GetPublicWidgetConfigResponse(_message.Message):
    __slots__ = ("widget_config", "operators_online", "online_operator_count")
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    OPERATORS_ONLINE_FIELD_NUMBER: _ClassVar[int]
    ONLINE_OPERATOR_COUNT_FIELD_NUMBER: _ClassVar[int]
    widget_config: WidgetConfig
    operators_online: bool
    online_operator_count: int
    def __init__(self, widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ..., operators_online: _Optional[bool] = ..., online_operator_count: _Optional[int] = ...) -> None: ...

class GenerateWidgetScriptRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GenerateWidgetScriptResponse(_message.Message):
    __slots__ = ("script", "script_url", "identity_secret")
    SCRIPT_FIELD_NUMBER: _ClassVar[int]
    SCRIPT_URL_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_SECRET_FIELD_NUMBER: _ClassVar[int]
    script: str
    script_url: str
    identity_secret: str
    def __init__(self, script: _Optional[str] = ..., script_url: _Optional[str] = ..., identity_secret: _Optional[str] = ...) -> None: ...

class GetOrCreateWidgetConfigRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetOrCreateWidgetConfigResponse(_message.Message):
    __slots__ = ("widget_config",)
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    widget_config: WidgetConfig
    def __init__(self, widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ...) -> None: ...

class SaveWidgetConfigRequest(_message.Message):
    __slots__ = ("widget_config",)
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    widget_config: WidgetConfig
    def __init__(self, widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ...) -> None: ...

class SaveWidgetConfigResponse(_message.Message):
    __slots__ = ("widget_config",)
    WIDGET_CONFIG_FIELD_NUMBER: _ClassVar[int]
    widget_config: WidgetConfig
    def __init__(self, widget_config: _Optional[_Union[WidgetConfig, _Mapping]] = ...) -> None: ...
