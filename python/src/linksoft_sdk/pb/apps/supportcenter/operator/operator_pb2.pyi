import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RingTone(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RING_TONE_CLASSIC: _ClassVar[RingTone]
    RING_TONE_PHONE: _ClassVar[RingTone]
    RING_TONE_DOORBELL: _ClassVar[RingTone]
    RING_TONE_MARIMBA: _ClassVar[RingTone]
    RING_TONE_ARPEGGIO: _ClassVar[RingTone]
    RING_TONE_PULSE: _ClassVar[RingTone]
    RING_TONE_BELL: _ClassVar[RingTone]
    RING_TONE_SIREN: _ClassVar[RingTone]
    RING_TONE_TRILL: _ClassVar[RingTone]
    RING_TONE_BIRD: _ClassVar[RingTone]
    RING_TONE_XYLOPHONE: _ClassVar[RingTone]
    RING_TONE_FANFARE: _ClassVar[RingTone]
    RING_TONE_RETRO: _ClassVar[RingTone]
    RING_TONE_WAVE: _ClassVar[RingTone]
    RING_TONE_CHIMES: _ClassVar[RingTone]
    RING_TONE_HARP: _ClassVar[RingTone]

class MessageTone(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MESSAGE_TONE_CLASSIC: _ClassVar[MessageTone]
    MESSAGE_TONE_DROP: _ClassVar[MessageTone]
    MESSAGE_TONE_POP: _ClassVar[MessageTone]
    MESSAGE_TONE_DOUBLE_BEEP: _ClassVar[MessageTone]
    MESSAGE_TONE_CHIME: _ClassVar[MessageTone]
    MESSAGE_TONE_CRYSTAL: _ClassVar[MessageTone]
    MESSAGE_TONE_SOFT: _ClassVar[MessageTone]
    MESSAGE_TONE_CLICK: _ClassVar[MessageTone]
    MESSAGE_TONE_BUBBLE: _ClassVar[MessageTone]
    MESSAGE_TONE_DING: _ClassVar[MessageTone]
    MESSAGE_TONE_KNOCK: _ClassVar[MessageTone]
    MESSAGE_TONE_WHISTLE: _ClassVar[MessageTone]
    MESSAGE_TONE_NOTE: _ClassVar[MessageTone]
    MESSAGE_TONE_COIN: _ClassVar[MessageTone]
    MESSAGE_TONE_BLIP: _ClassVar[MessageTone]
    MESSAGE_TONE_DESCENT: _ClassVar[MessageTone]
    MESSAGE_TONE_VIBRATE: _ClassVar[MessageTone]
    MESSAGE_TONE_SEESAW: _ClassVar[MessageTone]
    MESSAGE_TONE_CHORD: _ClassVar[MessageTone]
    MESSAGE_TONE_BUZZ: _ClassVar[MessageTone]
    MESSAGE_TONE_LASER: _ClassVar[MessageTone]
    MESSAGE_TONE_MARIMBA: _ClassVar[MessageTone]
    MESSAGE_TONE_ATTENTION: _ClassVar[MessageTone]
    MESSAGE_TONE_HORN: _ClassVar[MessageTone]
    MESSAGE_TONE_BASS: _ClassVar[MessageTone]
    MESSAGE_TONE_TINKLE: _ClassVar[MessageTone]
    MESSAGE_TONE_ROBOT: _ClassVar[MessageTone]
    MESSAGE_TONE_SONAR: _ClassVar[MessageTone]
RING_TONE_CLASSIC: RingTone
RING_TONE_PHONE: RingTone
RING_TONE_DOORBELL: RingTone
RING_TONE_MARIMBA: RingTone
RING_TONE_ARPEGGIO: RingTone
RING_TONE_PULSE: RingTone
RING_TONE_BELL: RingTone
RING_TONE_SIREN: RingTone
RING_TONE_TRILL: RingTone
RING_TONE_BIRD: RingTone
RING_TONE_XYLOPHONE: RingTone
RING_TONE_FANFARE: RingTone
RING_TONE_RETRO: RingTone
RING_TONE_WAVE: RingTone
RING_TONE_CHIMES: RingTone
RING_TONE_HARP: RingTone
MESSAGE_TONE_CLASSIC: MessageTone
MESSAGE_TONE_DROP: MessageTone
MESSAGE_TONE_POP: MessageTone
MESSAGE_TONE_DOUBLE_BEEP: MessageTone
MESSAGE_TONE_CHIME: MessageTone
MESSAGE_TONE_CRYSTAL: MessageTone
MESSAGE_TONE_SOFT: MessageTone
MESSAGE_TONE_CLICK: MessageTone
MESSAGE_TONE_BUBBLE: MessageTone
MESSAGE_TONE_DING: MessageTone
MESSAGE_TONE_KNOCK: MessageTone
MESSAGE_TONE_WHISTLE: MessageTone
MESSAGE_TONE_NOTE: MessageTone
MESSAGE_TONE_COIN: MessageTone
MESSAGE_TONE_BLIP: MessageTone
MESSAGE_TONE_DESCENT: MessageTone
MESSAGE_TONE_VIBRATE: MessageTone
MESSAGE_TONE_SEESAW: MessageTone
MESSAGE_TONE_CHORD: MessageTone
MESSAGE_TONE_BUZZ: MessageTone
MESSAGE_TONE_LASER: MessageTone
MESSAGE_TONE_MARIMBA: MessageTone
MESSAGE_TONE_ATTENTION: MessageTone
MESSAGE_TONE_HORN: MessageTone
MESSAGE_TONE_BASS: MessageTone
MESSAGE_TONE_TINKLE: MessageTone
MESSAGE_TONE_ROBOT: MessageTone
MESSAGE_TONE_SONAR: MessageTone

class Operator(_message.Message):
    __slots__ = ("id", "user_id", "name", "email", "active", "max_concurrent_chats", "department_ids", "preferences", "basic_fields", "avatar_link")
    ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    MAX_CONCURRENT_CHATS_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    AVATAR_LINK_FIELD_NUMBER: _ClassVar[int]
    id: str
    user_id: str
    name: str
    email: str
    active: bool
    max_concurrent_chats: int
    department_ids: _containers.RepeatedScalarFieldContainer[str]
    preferences: OperatorPreferences
    basic_fields: _metadata_pb2.BasicFields
    avatar_link: str
    def __init__(self, id: _Optional[str] = ..., user_id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., active: _Optional[bool] = ..., max_concurrent_chats: _Optional[int] = ..., department_ids: _Optional[_Iterable[str]] = ..., preferences: _Optional[_Union[OperatorPreferences, _Mapping]] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., avatar_link: _Optional[str] = ...) -> None: ...

class OperatorPreferences(_message.Message):
    __slots__ = ("mute_sound", "desktop_notifications", "auto_accept", "sign_with_name", "open_next_on_resolve", "pinned_case_ids", "ring_tone", "message_tone", "sound_volume")
    MUTE_SOUND_FIELD_NUMBER: _ClassVar[int]
    DESKTOP_NOTIFICATIONS_FIELD_NUMBER: _ClassVar[int]
    AUTO_ACCEPT_FIELD_NUMBER: _ClassVar[int]
    SIGN_WITH_NAME_FIELD_NUMBER: _ClassVar[int]
    OPEN_NEXT_ON_RESOLVE_FIELD_NUMBER: _ClassVar[int]
    PINNED_CASE_IDS_FIELD_NUMBER: _ClassVar[int]
    RING_TONE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_TONE_FIELD_NUMBER: _ClassVar[int]
    SOUND_VOLUME_FIELD_NUMBER: _ClassVar[int]
    mute_sound: bool
    desktop_notifications: bool
    auto_accept: bool
    sign_with_name: bool
    open_next_on_resolve: bool
    pinned_case_ids: _containers.RepeatedScalarFieldContainer[str]
    ring_tone: RingTone
    message_tone: MessageTone
    sound_volume: int
    def __init__(self, mute_sound: _Optional[bool] = ..., desktop_notifications: _Optional[bool] = ..., auto_accept: _Optional[bool] = ..., sign_with_name: _Optional[bool] = ..., open_next_on_resolve: _Optional[bool] = ..., pinned_case_ids: _Optional[_Iterable[str]] = ..., ring_tone: _Optional[_Union[RingTone, str]] = ..., message_tone: _Optional[_Union[MessageTone, str]] = ..., sound_volume: _Optional[int] = ...) -> None: ...

class CreateOperatorRequest(_message.Message):
    __slots__ = ("operator",)
    OPERATOR_FIELD_NUMBER: _ClassVar[int]
    operator: Operator
    def __init__(self, operator: _Optional[_Union[Operator, _Mapping]] = ...) -> None: ...

class CreateOperatorResponse(_message.Message):
    __slots__ = ("operator",)
    OPERATOR_FIELD_NUMBER: _ClassVar[int]
    operator: Operator
    def __init__(self, operator: _Optional[_Union[Operator, _Mapping]] = ...) -> None: ...

class UpdateOperatorRequest(_message.Message):
    __slots__ = ("id", "operator", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    operator: Operator
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., operator: _Optional[_Union[Operator, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateOperatorResponse(_message.Message):
    __slots__ = ("operator",)
    OPERATOR_FIELD_NUMBER: _ClassVar[int]
    operator: Operator
    def __init__(self, operator: _Optional[_Union[Operator, _Mapping]] = ...) -> None: ...

class DeleteOperatorRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteOperatorResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetOperatorRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetOperatorResponse(_message.Message):
    __slots__ = ("operator",)
    OPERATOR_FIELD_NUMBER: _ClassVar[int]
    operator: Operator
    def __init__(self, operator: _Optional[_Union[Operator, _Mapping]] = ...) -> None: ...

class ListOperatorRequest(_message.Message):
    __slots__ = ("ids", "only_active", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    ONLY_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    only_active: bool
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., only_active: _Optional[bool] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListOperatorResponse(_message.Message):
    __slots__ = ("operatorList", "next_page_token", "online_user_ids")
    OPERATORLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    ONLINE_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    operatorList: _containers.RepeatedCompositeFieldContainer[Operator]
    next_page_token: str
    online_user_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, operatorList: _Optional[_Iterable[_Union[Operator, _Mapping]]] = ..., next_page_token: _Optional[str] = ..., online_user_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class GetMyPreferencesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateMyPreferencesRequest(_message.Message):
    __slots__ = ("preferences", "update_mask")
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    preferences: OperatorPreferences
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, preferences: _Optional[_Union[OperatorPreferences, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class OperatorPreferencesResponse(_message.Message):
    __slots__ = ("preferences",)
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    preferences: OperatorPreferences
    def __init__(self, preferences: _Optional[_Union[OperatorPreferences, _Mapping]] = ...) -> None: ...

class ListMyPhrasesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListMyPhrasesResponse(_message.Message):
    __slots__ = ("phrases", "team_phrases")
    PHRASES_FIELD_NUMBER: _ClassVar[int]
    TEAM_PHRASES_FIELD_NUMBER: _ClassVar[int]
    phrases: _containers.RepeatedCompositeFieldContainer[OperatorPhrase]
    team_phrases: _containers.RepeatedCompositeFieldContainer[OperatorPhrase]
    def __init__(self, phrases: _Optional[_Iterable[_Union[OperatorPhrase, _Mapping]]] = ..., team_phrases: _Optional[_Iterable[_Union[OperatorPhrase, _Mapping]]] = ...) -> None: ...

class OperatorPhrase(_message.Message):
    __slots__ = ("text", "uses", "last_used_at")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    USES_FIELD_NUMBER: _ClassVar[int]
    LAST_USED_AT_FIELD_NUMBER: _ClassVar[int]
    text: str
    uses: int
    last_used_at: _timestamp_pb2.Timestamp
    def __init__(self, text: _Optional[str] = ..., uses: _Optional[int] = ..., last_used_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
