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

class TipoEvento(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_EVENTO_UNSPECIFIED: _ClassVar[TipoEvento]
    TIPO_EVENTO_PROVENTO: _ClassVar[TipoEvento]
    TIPO_EVENTO_DESCONTO: _ClassVar[TipoEvento]
    TIPO_EVENTO_INFORMATIVO: _ClassVar[TipoEvento]

class CalculoEvento(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CALCULO_EVENTO_UNSPECIFIED: _ClassVar[CalculoEvento]
    CALCULO_EVENTO_INFORMADO: _ClassVar[CalculoEvento]
    CALCULO_EVENTO_VALOR_FIXO: _ClassVar[CalculoEvento]
    CALCULO_EVENTO_PERCENTUAL_SALARIO: _ClassVar[CalculoEvento]
    CALCULO_EVENTO_HORAS: _ClassVar[CalculoEvento]
    CALCULO_EVENTO_DIAS: _ClassVar[CalculoEvento]

class OrigemEvento(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORIGEM_EVENTO_UNSPECIFIED: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_SALARIO: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_HORA_EXTRA_50: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_HORA_EXTRA_100: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_ADICIONAL_NOTURNO: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_FALTA: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_ATRASO: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_VALE: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_ADIANTAMENTO: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_BENEFICIO: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_FERIAS: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_TERCO_FERIAS: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_ABONO_FERIAS: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_DECIMO_TERCEIRO: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_ADIANTAMENTO_DECIMO: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_INSS: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_IRRF: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_FGTS: _ClassVar[OrigemEvento]
    ORIGEM_EVENTO_AFASTAMENTO: _ClassVar[OrigemEvento]
TIPO_EVENTO_UNSPECIFIED: TipoEvento
TIPO_EVENTO_PROVENTO: TipoEvento
TIPO_EVENTO_DESCONTO: TipoEvento
TIPO_EVENTO_INFORMATIVO: TipoEvento
CALCULO_EVENTO_UNSPECIFIED: CalculoEvento
CALCULO_EVENTO_INFORMADO: CalculoEvento
CALCULO_EVENTO_VALOR_FIXO: CalculoEvento
CALCULO_EVENTO_PERCENTUAL_SALARIO: CalculoEvento
CALCULO_EVENTO_HORAS: CalculoEvento
CALCULO_EVENTO_DIAS: CalculoEvento
ORIGEM_EVENTO_UNSPECIFIED: OrigemEvento
ORIGEM_EVENTO_SALARIO: OrigemEvento
ORIGEM_EVENTO_HORA_EXTRA_50: OrigemEvento
ORIGEM_EVENTO_HORA_EXTRA_100: OrigemEvento
ORIGEM_EVENTO_ADICIONAL_NOTURNO: OrigemEvento
ORIGEM_EVENTO_FALTA: OrigemEvento
ORIGEM_EVENTO_ATRASO: OrigemEvento
ORIGEM_EVENTO_VALE: OrigemEvento
ORIGEM_EVENTO_ADIANTAMENTO: OrigemEvento
ORIGEM_EVENTO_BENEFICIO: OrigemEvento
ORIGEM_EVENTO_FERIAS: OrigemEvento
ORIGEM_EVENTO_TERCO_FERIAS: OrigemEvento
ORIGEM_EVENTO_ABONO_FERIAS: OrigemEvento
ORIGEM_EVENTO_DECIMO_TERCEIRO: OrigemEvento
ORIGEM_EVENTO_ADIANTAMENTO_DECIMO: OrigemEvento
ORIGEM_EVENTO_INSS: OrigemEvento
ORIGEM_EVENTO_IRRF: OrigemEvento
ORIGEM_EVENTO_FGTS: OrigemEvento
ORIGEM_EVENTO_AFASTAMENTO: OrigemEvento

class EventoFolha(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "codigo", "nome", "tipo", "calculo", "valor", "fator", "origem", "ativo")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    CALCULO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    FATOR_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    ATIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    codigo: str
    nome: str
    tipo: TipoEvento
    calculo: CalculoEvento
    valor: float
    fator: float
    origem: OrigemEvento
    ativo: bool
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., codigo: _Optional[str] = ..., nome: _Optional[str] = ..., tipo: _Optional[_Union[TipoEvento, str]] = ..., calculo: _Optional[_Union[CalculoEvento, str]] = ..., valor: _Optional[float] = ..., fator: _Optional[float] = ..., origem: _Optional[_Union[OrigemEvento, str]] = ..., ativo: _Optional[bool] = ...) -> None: ...

class CreateEventoFolhaRequest(_message.Message):
    __slots__ = ("evento_folha",)
    EVENTO_FOLHA_FIELD_NUMBER: _ClassVar[int]
    evento_folha: EventoFolha
    def __init__(self, evento_folha: _Optional[_Union[EventoFolha, _Mapping]] = ...) -> None: ...

class CreateEventoFolhaResponse(_message.Message):
    __slots__ = ("evento_folha",)
    EVENTO_FOLHA_FIELD_NUMBER: _ClassVar[int]
    evento_folha: EventoFolha
    def __init__(self, evento_folha: _Optional[_Union[EventoFolha, _Mapping]] = ...) -> None: ...

class UpdateEventoFolhaRequest(_message.Message):
    __slots__ = ("id", "evento_folha", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    EVENTO_FOLHA_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    evento_folha: EventoFolha
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., evento_folha: _Optional[_Union[EventoFolha, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateEventoFolhaResponse(_message.Message):
    __slots__ = ("evento_folha",)
    EVENTO_FOLHA_FIELD_NUMBER: _ClassVar[int]
    evento_folha: EventoFolha
    def __init__(self, evento_folha: _Optional[_Union[EventoFolha, _Mapping]] = ...) -> None: ...

class DeleteEventoFolhaRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteEventoFolhaResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEventoFolhaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEventoFolhaResponse(_message.Message):
    __slots__ = ("evento_folha",)
    EVENTO_FOLHA_FIELD_NUMBER: _ClassVar[int]
    evento_folha: EventoFolha
    def __init__(self, evento_folha: _Optional[_Union[EventoFolha, _Mapping]] = ...) -> None: ...

class ListEventoFolhaRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListEventoFolhaResponse(_message.Message):
    __slots__ = ("evento_folha_list",)
    EVENTO_FOLHA_LIST_FIELD_NUMBER: _ClassVar[int]
    evento_folha_list: _containers.RepeatedCompositeFieldContainer[EventoFolha]
    def __init__(self, evento_folha_list: _Optional[_Iterable[_Union[EventoFolha, _Mapping]]] = ...) -> None: ...
