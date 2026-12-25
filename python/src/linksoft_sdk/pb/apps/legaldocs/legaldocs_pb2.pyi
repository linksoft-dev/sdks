from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PartyRole(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PARTY_ROLE_UNSPECIFIED: _ClassVar[PartyRole]
    PARTY_ROLE_CONTRACTOR: _ClassVar[PartyRole]
    PARTY_ROLE_CONTRACTED: _ClassVar[PartyRole]
    PARTY_ROLE_WITNESS: _ClassVar[PartyRole]
    PARTY_ROLE_GUARANTOR: _ClassVar[PartyRole]
    PARTY_ROLE_OTHER: _ClassVar[PartyRole]
PARTY_ROLE_UNSPECIFIED: PartyRole
PARTY_ROLE_CONTRACTOR: PartyRole
PARTY_ROLE_CONTRACTED: PartyRole
PARTY_ROLE_WITNESS: PartyRole
PARTY_ROLE_GUARANTOR: PartyRole
PARTY_ROLE_OTHER: PartyRole

class Party(_message.Message):
    __slots__ = ("id", "role", "name", "document", "email", "phone", "person_id", "signs")
    ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNS_FIELD_NUMBER: _ClassVar[int]
    id: str
    role: PartyRole
    name: str
    document: str
    email: str
    phone: str
    person_id: str
    signs: bool
    def __init__(self, id: _Optional[str] = ..., role: _Optional[_Union[PartyRole, str]] = ..., name: _Optional[str] = ..., document: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ..., person_id: _Optional[str] = ..., signs: _Optional[bool] = ...) -> None: ...

class Variable(_message.Message):
    __slots__ = ("key", "label", "kind")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    kind: str
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class VariableGroup(_message.Message):
    __slots__ = ("source", "label", "variables")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    VARIABLES_FIELD_NUMBER: _ClassVar[int]
    source: str
    label: str
    variables: _containers.RepeatedCompositeFieldContainer[Variable]
    def __init__(self, source: _Optional[str] = ..., label: _Optional[str] = ..., variables: _Optional[_Iterable[_Union[Variable, _Mapping]]] = ...) -> None: ...

class VariablesRequest(_message.Message):
    __slots__ = ("source_type",)
    SOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    source_type: str
    def __init__(self, source_type: _Optional[str] = ...) -> None: ...

class VariablesResponse(_message.Message):
    __slots__ = ("groups", "formats")
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    FORMATS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[VariableGroup]
    formats: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, groups: _Optional[_Iterable[_Union[VariableGroup, _Mapping]]] = ..., formats: _Optional[_Iterable[str]] = ...) -> None: ...

class PreviewRequest(_message.Message):
    __slots__ = ("html", "source_type", "record_id")
    HTML_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    html: str
    source_type: str
    record_id: str
    def __init__(self, html: _Optional[str] = ..., source_type: _Optional[str] = ..., record_id: _Optional[str] = ...) -> None: ...

class PreviewResponse(_message.Message):
    __slots__ = ("html",)
    HTML_FIELD_NUMBER: _ClassVar[int]
    html: str
    def __init__(self, html: _Optional[str] = ...) -> None: ...

class ImportAiRequest(_message.Message):
    __slots__ = ("html", "source_type", "ai_integration_id", "instructions")
    HTML_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    AI_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    html: str
    source_type: str
    ai_integration_id: str
    instructions: str
    def __init__(self, html: _Optional[str] = ..., source_type: _Optional[str] = ..., ai_integration_id: _Optional[str] = ..., instructions: _Optional[str] = ...) -> None: ...

class ImportAiResponse(_message.Message):
    __slots__ = ("html", "replaced", "warnings", "conditions")
    HTML_FIELD_NUMBER: _ClassVar[int]
    REPLACED_FIELD_NUMBER: _ClassVar[int]
    WARNINGS_FIELD_NUMBER: _ClassVar[int]
    CONDITIONS_FIELD_NUMBER: _ClassVar[int]
    html: str
    replaced: int
    warnings: _containers.RepeatedScalarFieldContainer[str]
    conditions: int
    def __init__(self, html: _Optional[str] = ..., replaced: _Optional[int] = ..., warnings: _Optional[_Iterable[str]] = ..., conditions: _Optional[int] = ...) -> None: ...
