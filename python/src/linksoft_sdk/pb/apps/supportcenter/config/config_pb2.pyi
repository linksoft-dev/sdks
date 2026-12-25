from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RoutingStrategy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ROUTING_STRATEGY_UNSPECIFIED: _ClassVar[RoutingStrategy]
    ROUTING_STRATEGY_ROUND_ROBIN: _ClassVar[RoutingStrategy]
    ROUTING_STRATEGY_LEAST_BUSY: _ClassVar[RoutingStrategy]
    ROUTING_STRATEGY_RANDOM: _ClassVar[RoutingStrategy]
    ROUTING_STRATEGY_MANUAL: _ClassVar[RoutingStrategy]

class AntispamMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ANTISPAM_MODE_UNSPECIFIED: _ClassVar[AntispamMode]
    ANTISPAM_MODE_ACTIVE: _ClassVar[AntispamMode]
    ANTISPAM_MODE_MONITOR: _ClassVar[AntispamMode]
    ANTISPAM_MODE_DISABLED: _ClassVar[AntispamMode]

class TriageTimeoutAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRIAGE_TIMEOUT_ACTION_UNSPECIFIED: _ClassVar[TriageTimeoutAction]
    TRIAGE_TIMEOUT_ACTION_CLOSE: _ClassVar[TriageTimeoutAction]
    TRIAGE_TIMEOUT_ACTION_REPEAT: _ClassVar[TriageTimeoutAction]

class TranscriptEmailMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRANSCRIPT_EMAIL_MODE_UNSPECIFIED: _ClassVar[TranscriptEmailMode]
    TRANSCRIPT_EMAIL_MODE_NOTIFICATION_EMAILS: _ClassVar[TranscriptEmailMode]
    TRANSCRIPT_EMAIL_MODE_NOTIFICATION_AND_OPERATOR: _ClassVar[TranscriptEmailMode]
ROUTING_STRATEGY_UNSPECIFIED: RoutingStrategy
ROUTING_STRATEGY_ROUND_ROBIN: RoutingStrategy
ROUTING_STRATEGY_LEAST_BUSY: RoutingStrategy
ROUTING_STRATEGY_RANDOM: RoutingStrategy
ROUTING_STRATEGY_MANUAL: RoutingStrategy
ANTISPAM_MODE_UNSPECIFIED: AntispamMode
ANTISPAM_MODE_ACTIVE: AntispamMode
ANTISPAM_MODE_MONITOR: AntispamMode
ANTISPAM_MODE_DISABLED: AntispamMode
TRIAGE_TIMEOUT_ACTION_UNSPECIFIED: TriageTimeoutAction
TRIAGE_TIMEOUT_ACTION_CLOSE: TriageTimeoutAction
TRIAGE_TIMEOUT_ACTION_REPEAT: TriageTimeoutAction
TRANSCRIPT_EMAIL_MODE_UNSPECIFIED: TranscriptEmailMode
TRANSCRIPT_EMAIL_MODE_NOTIFICATION_EMAILS: TranscriptEmailMode
TRANSCRIPT_EMAIL_MODE_NOTIFICATION_AND_OPERATOR: TranscriptEmailMode

class BusinessHoursEntry(_message.Message):
    __slots__ = ("day_of_week", "start_time", "end_time", "enabled")
    DAY_OF_WEEK_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    day_of_week: int
    start_time: str
    end_time: str
    enabled: bool
    def __init__(self, day_of_week: _Optional[int] = ..., start_time: _Optional[str] = ..., end_time: _Optional[str] = ..., enabled: _Optional[bool] = ...) -> None: ...

class AttachmentPolicy(_message.Message):
    __slots__ = ("max_size_bytes", "allowed_mime_types", "max_attachments_per_message")
    MAX_SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_MIME_TYPES_FIELD_NUMBER: _ClassVar[int]
    MAX_ATTACHMENTS_PER_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    max_size_bytes: int
    allowed_mime_types: _containers.RepeatedScalarFieldContainer[str]
    max_attachments_per_message: int
    def __init__(self, max_size_bytes: _Optional[int] = ..., allowed_mime_types: _Optional[_Iterable[str]] = ..., max_attachments_per_message: _Optional[int] = ...) -> None: ...

class AntispamPolicy(_message.Message):
    __slots__ = ("mode", "max_new_cases_per_hour_per_ip", "max_new_cases_per_hour_per_visitor", "ai_evaluation")
    MODE_FIELD_NUMBER: _ClassVar[int]
    MAX_NEW_CASES_PER_HOUR_PER_IP_FIELD_NUMBER: _ClassVar[int]
    MAX_NEW_CASES_PER_HOUR_PER_VISITOR_FIELD_NUMBER: _ClassVar[int]
    AI_EVALUATION_FIELD_NUMBER: _ClassVar[int]
    mode: AntispamMode
    max_new_cases_per_hour_per_ip: int
    max_new_cases_per_hour_per_visitor: int
    ai_evaluation: bool
    def __init__(self, mode: _Optional[_Union[AntispamMode, str]] = ..., max_new_cases_per_hour_per_ip: _Optional[int] = ..., max_new_cases_per_hour_per_visitor: _Optional[int] = ..., ai_evaluation: _Optional[bool] = ...) -> None: ...

class SupportCenterConfig(_message.Message):
    __slots__ = ("id", "auto_routing_enabled", "routing_strategy", "max_active_chats_per_operator", "business_hours", "timezone", "enforce_business_hours", "auto_close_timeout_minutes", "auto_close_message", "default_department_id", "csat_enabled", "csat_question", "show_queue_position", "queue_message", "inactivity_warning_minutes", "inactivity_message", "basic_fields", "attachment_policy", "csat_scale", "csat_thanks_message", "csat_delay_minutes", "default_language", "unanswered_alert_enabled", "unanswered_alert_minutes", "unanswered_alert_emails", "ring_timeout_seconds", "inactivity_close_minutes", "antispam_policy", "campaign_webhook_key", "unanswered_rescue_minutes", "identify_operator_in_messages", "queue_message_disabled", "offline_message_emails", "offline_message_plain_text", "offline_message_interval_minutes", "transcript_email_mode", "min_online_operators", "resolved_notice_disabled", "always_new_case", "suggest_team_phrases", "ai_learning_enabled", "triage_timeout_minutes", "triage_timeout_action", "triage_timeout_message", "alert_team_on_ai_cases", "audio_transcription_enabled", "video_transcription_enabled")
    ID_FIELD_NUMBER: _ClassVar[int]
    AUTO_ROUTING_ENABLED_FIELD_NUMBER: _ClassVar[int]
    ROUTING_STRATEGY_FIELD_NUMBER: _ClassVar[int]
    MAX_ACTIVE_CHATS_PER_OPERATOR_FIELD_NUMBER: _ClassVar[int]
    BUSINESS_HOURS_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    ENFORCE_BUSINESS_HOURS_FIELD_NUMBER: _ClassVar[int]
    AUTO_CLOSE_TIMEOUT_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AUTO_CLOSE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    CSAT_ENABLED_FIELD_NUMBER: _ClassVar[int]
    CSAT_QUESTION_FIELD_NUMBER: _ClassVar[int]
    SHOW_QUEUE_POSITION_FIELD_NUMBER: _ClassVar[int]
    QUEUE_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    INACTIVITY_WARNING_MINUTES_FIELD_NUMBER: _ClassVar[int]
    INACTIVITY_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENT_POLICY_FIELD_NUMBER: _ClassVar[int]
    CSAT_SCALE_FIELD_NUMBER: _ClassVar[int]
    CSAT_THANKS_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    CSAT_DELAY_MINUTES_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    UNANSWERED_ALERT_ENABLED_FIELD_NUMBER: _ClassVar[int]
    UNANSWERED_ALERT_MINUTES_FIELD_NUMBER: _ClassVar[int]
    UNANSWERED_ALERT_EMAILS_FIELD_NUMBER: _ClassVar[int]
    RING_TIMEOUT_SECONDS_FIELD_NUMBER: _ClassVar[int]
    INACTIVITY_CLOSE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    ANTISPAM_POLICY_FIELD_NUMBER: _ClassVar[int]
    CAMPAIGN_WEBHOOK_KEY_FIELD_NUMBER: _ClassVar[int]
    UNANSWERED_RESCUE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    IDENTIFY_OPERATOR_IN_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    QUEUE_MESSAGE_DISABLED_FIELD_NUMBER: _ClassVar[int]
    OFFLINE_MESSAGE_EMAILS_FIELD_NUMBER: _ClassVar[int]
    OFFLINE_MESSAGE_PLAIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    OFFLINE_MESSAGE_INTERVAL_MINUTES_FIELD_NUMBER: _ClassVar[int]
    TRANSCRIPT_EMAIL_MODE_FIELD_NUMBER: _ClassVar[int]
    MIN_ONLINE_OPERATORS_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_NOTICE_DISABLED_FIELD_NUMBER: _ClassVar[int]
    ALWAYS_NEW_CASE_FIELD_NUMBER: _ClassVar[int]
    SUGGEST_TEAM_PHRASES_FIELD_NUMBER: _ClassVar[int]
    AI_LEARNING_ENABLED_FIELD_NUMBER: _ClassVar[int]
    TRIAGE_TIMEOUT_MINUTES_FIELD_NUMBER: _ClassVar[int]
    TRIAGE_TIMEOUT_ACTION_FIELD_NUMBER: _ClassVar[int]
    TRIAGE_TIMEOUT_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ALERT_TEAM_ON_AI_CASES_FIELD_NUMBER: _ClassVar[int]
    AUDIO_TRANSCRIPTION_ENABLED_FIELD_NUMBER: _ClassVar[int]
    VIDEO_TRANSCRIPTION_ENABLED_FIELD_NUMBER: _ClassVar[int]
    id: str
    auto_routing_enabled: bool
    routing_strategy: RoutingStrategy
    max_active_chats_per_operator: int
    business_hours: _containers.RepeatedCompositeFieldContainer[BusinessHoursEntry]
    timezone: str
    enforce_business_hours: bool
    auto_close_timeout_minutes: int
    auto_close_message: str
    default_department_id: str
    csat_enabled: bool
    csat_question: str
    show_queue_position: bool
    queue_message: str
    inactivity_warning_minutes: int
    inactivity_message: str
    basic_fields: _metadata_pb2.BasicFields
    attachment_policy: AttachmentPolicy
    csat_scale: int
    csat_thanks_message: str
    csat_delay_minutes: int
    default_language: str
    unanswered_alert_enabled: bool
    unanswered_alert_minutes: int
    unanswered_alert_emails: _containers.RepeatedScalarFieldContainer[str]
    ring_timeout_seconds: int
    inactivity_close_minutes: int
    antispam_policy: AntispamPolicy
    campaign_webhook_key: str
    unanswered_rescue_minutes: int
    identify_operator_in_messages: bool
    queue_message_disabled: bool
    offline_message_emails: _containers.RepeatedScalarFieldContainer[str]
    offline_message_plain_text: bool
    offline_message_interval_minutes: int
    transcript_email_mode: TranscriptEmailMode
    min_online_operators: int
    resolved_notice_disabled: bool
    always_new_case: bool
    suggest_team_phrases: bool
    ai_learning_enabled: bool
    triage_timeout_minutes: int
    triage_timeout_action: TriageTimeoutAction
    triage_timeout_message: str
    alert_team_on_ai_cases: bool
    audio_transcription_enabled: bool
    video_transcription_enabled: bool
    def __init__(self, id: _Optional[str] = ..., auto_routing_enabled: _Optional[bool] = ..., routing_strategy: _Optional[_Union[RoutingStrategy, str]] = ..., max_active_chats_per_operator: _Optional[int] = ..., business_hours: _Optional[_Iterable[_Union[BusinessHoursEntry, _Mapping]]] = ..., timezone: _Optional[str] = ..., enforce_business_hours: _Optional[bool] = ..., auto_close_timeout_minutes: _Optional[int] = ..., auto_close_message: _Optional[str] = ..., default_department_id: _Optional[str] = ..., csat_enabled: _Optional[bool] = ..., csat_question: _Optional[str] = ..., show_queue_position: _Optional[bool] = ..., queue_message: _Optional[str] = ..., inactivity_warning_minutes: _Optional[int] = ..., inactivity_message: _Optional[str] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., attachment_policy: _Optional[_Union[AttachmentPolicy, _Mapping]] = ..., csat_scale: _Optional[int] = ..., csat_thanks_message: _Optional[str] = ..., csat_delay_minutes: _Optional[int] = ..., default_language: _Optional[str] = ..., unanswered_alert_enabled: _Optional[bool] = ..., unanswered_alert_minutes: _Optional[int] = ..., unanswered_alert_emails: _Optional[_Iterable[str]] = ..., ring_timeout_seconds: _Optional[int] = ..., inactivity_close_minutes: _Optional[int] = ..., antispam_policy: _Optional[_Union[AntispamPolicy, _Mapping]] = ..., campaign_webhook_key: _Optional[str] = ..., unanswered_rescue_minutes: _Optional[int] = ..., identify_operator_in_messages: _Optional[bool] = ..., queue_message_disabled: _Optional[bool] = ..., offline_message_emails: _Optional[_Iterable[str]] = ..., offline_message_plain_text: _Optional[bool] = ..., offline_message_interval_minutes: _Optional[int] = ..., transcript_email_mode: _Optional[_Union[TranscriptEmailMode, str]] = ..., min_online_operators: _Optional[int] = ..., resolved_notice_disabled: _Optional[bool] = ..., always_new_case: _Optional[bool] = ..., suggest_team_phrases: _Optional[bool] = ..., ai_learning_enabled: _Optional[bool] = ..., triage_timeout_minutes: _Optional[int] = ..., triage_timeout_action: _Optional[_Union[TriageTimeoutAction, str]] = ..., triage_timeout_message: _Optional[str] = ..., alert_team_on_ai_cases: _Optional[bool] = ..., audio_transcription_enabled: _Optional[bool] = ..., video_transcription_enabled: _Optional[bool] = ...) -> None: ...

class GetSupportCenterConfigRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetSupportCenterConfigResponse(_message.Message):
    __slots__ = ("config", "campaign_webhook_urls")
    class CampaignWebhookUrlsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    CAMPAIGN_WEBHOOK_URLS_FIELD_NUMBER: _ClassVar[int]
    config: SupportCenterConfig
    campaign_webhook_urls: _containers.ScalarMap[str, str]
    def __init__(self, config: _Optional[_Union[SupportCenterConfig, _Mapping]] = ..., campaign_webhook_urls: _Optional[_Mapping[str, str]] = ...) -> None: ...

class UpdateSupportCenterConfigRequest(_message.Message):
    __slots__ = ("config", "update_mask")
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    config: SupportCenterConfig
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, config: _Optional[_Union[SupportCenterConfig, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateSupportCenterConfigResponse(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: SupportCenterConfig
    def __init__(self, config: _Optional[_Union[SupportCenterConfig, _Mapping]] = ...) -> None: ...
