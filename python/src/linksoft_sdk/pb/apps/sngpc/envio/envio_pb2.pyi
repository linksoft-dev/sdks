import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SngpcEnvioTipo(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SNGPC_ENVIO_TIPO_UNSPECIFIED: _ClassVar[SngpcEnvioTipo]
    SNGPC_ENVIO_TIPO_MOVIMENTACAO: _ClassVar[SngpcEnvioTipo]
    SNGPC_ENVIO_TIPO_INVENTARIO: _ClassVar[SngpcEnvioTipo]

class SngpcEnvioStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SNGPC_ENVIO_STATUS_UNSPECIFIED: _ClassVar[SngpcEnvioStatus]
    SNGPC_ENVIO_STATUS_GERADO: _ClassVar[SngpcEnvioStatus]
    SNGPC_ENVIO_STATUS_TRANSMITIDO: _ClassVar[SngpcEnvioStatus]
    SNGPC_ENVIO_STATUS_VALIDADO: _ClassVar[SngpcEnvioStatus]
    SNGPC_ENVIO_STATUS_REJEITADO: _ClassVar[SngpcEnvioStatus]
    SNGPC_ENVIO_STATUS_ERRO: _ClassVar[SngpcEnvioStatus]
SNGPC_ENVIO_TIPO_UNSPECIFIED: SngpcEnvioTipo
SNGPC_ENVIO_TIPO_MOVIMENTACAO: SngpcEnvioTipo
SNGPC_ENVIO_TIPO_INVENTARIO: SngpcEnvioTipo
SNGPC_ENVIO_STATUS_UNSPECIFIED: SngpcEnvioStatus
SNGPC_ENVIO_STATUS_GERADO: SngpcEnvioStatus
SNGPC_ENVIO_STATUS_TRANSMITIDO: SngpcEnvioStatus
SNGPC_ENVIO_STATUS_VALIDADO: SngpcEnvioStatus
SNGPC_ENVIO_STATUS_REJEITADO: SngpcEnvioStatus
SNGPC_ENVIO_STATUS_ERRO: SngpcEnvioStatus

class SngpcEnvio(_message.Message):
    __slots__ = ("fields", "created_at", "updated_at", "user_id", "user_name", "id", "tipo", "data_inicio", "data_fim", "cnpj", "cpf_transmissor", "nome_arquivo", "xml", "hash", "status", "mensagem", "transmitido_em", "consultado_em", "quantidade_movimentos")
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    DATA_INICIO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIM_FIELD_NUMBER: _ClassVar[int]
    CNPJ_FIELD_NUMBER: _ClassVar[int]
    CPF_TRANSMISSOR_FIELD_NUMBER: _ClassVar[int]
    NOME_ARQUIVO_FIELD_NUMBER: _ClassVar[int]
    XML_FIELD_NUMBER: _ClassVar[int]
    HASH_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    MENSAGEM_FIELD_NUMBER: _ClassVar[int]
    TRANSMITIDO_EM_FIELD_NUMBER: _ClassVar[int]
    CONSULTADO_EM_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_MOVIMENTOS_FIELD_NUMBER: _ClassVar[int]
    fields: _metadata_pb2.BasicFields
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    tipo: SngpcEnvioTipo
    data_inicio: _timestamp_pb2.Timestamp
    data_fim: _timestamp_pb2.Timestamp
    cnpj: str
    cpf_transmissor: str
    nome_arquivo: str
    xml: str
    hash: str
    status: SngpcEnvioStatus
    mensagem: str
    transmitido_em: _timestamp_pb2.Timestamp
    consultado_em: _timestamp_pb2.Timestamp
    quantidade_movimentos: int
    def __init__(self, fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., tipo: _Optional[_Union[SngpcEnvioTipo, str]] = ..., data_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., cnpj: _Optional[str] = ..., cpf_transmissor: _Optional[str] = ..., nome_arquivo: _Optional[str] = ..., xml: _Optional[str] = ..., hash: _Optional[str] = ..., status: _Optional[_Union[SngpcEnvioStatus, str]] = ..., mensagem: _Optional[str] = ..., transmitido_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., consultado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., quantidade_movimentos: _Optional[int] = ...) -> None: ...

class CreateSngpcEnvioRequest(_message.Message):
    __slots__ = ("sngpcEnvio",)
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvio: SngpcEnvio
    def __init__(self, sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ...) -> None: ...

class CreateSngpcEnvioResponse(_message.Message):
    __slots__ = ("sngpcEnvio",)
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvio: SngpcEnvio
    def __init__(self, sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ...) -> None: ...

class UpdateSngpcEnvioRequest(_message.Message):
    __slots__ = ("id", "sngpcEnvio", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    sngpcEnvio: SngpcEnvio
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateSngpcEnvioResponse(_message.Message):
    __slots__ = ("sngpcEnvio",)
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvio: SngpcEnvio
    def __init__(self, sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ...) -> None: ...

class DeleteSngpcEnvioRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteSngpcEnvioResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetSngpcEnvioRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetSngpcEnvioResponse(_message.Message):
    __slots__ = ("sngpcEnvio",)
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvio: SngpcEnvio
    def __init__(self, sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ...) -> None: ...

class ListSngpcEnvioRequest(_message.Message):
    __slots__ = ("ids", "tipos", "statuses", "data_inicio_gte", "data_fim_lte", "filter", "page_size", "page_token")
    IDS_FIELD_NUMBER: _ClassVar[int]
    TIPOS_FIELD_NUMBER: _ClassVar[int]
    STATUSES_FIELD_NUMBER: _ClassVar[int]
    DATA_INICIO_GTE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIM_LTE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    tipos: _containers.RepeatedScalarFieldContainer[SngpcEnvioTipo]
    statuses: _containers.RepeatedScalarFieldContainer[SngpcEnvioStatus]
    data_inicio_gte: _timestamp_pb2.Timestamp
    data_fim_lte: _timestamp_pb2.Timestamp
    filter: _filter_pb2.Filter
    page_size: int
    page_token: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., tipos: _Optional[_Iterable[_Union[SngpcEnvioTipo, str]]] = ..., statuses: _Optional[_Iterable[_Union[SngpcEnvioStatus, str]]] = ..., data_inicio_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_fim_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListSngpcEnvioResponse(_message.Message):
    __slots__ = ("sngpcEnvioList", "next_page_token")
    SNGPCENVIOLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvioList: _containers.RepeatedCompositeFieldContainer[SngpcEnvio]
    next_page_token: str
    def __init__(self, sngpcEnvioList: _Optional[_Iterable[_Union[SngpcEnvio, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GerarSngpcEnvioRequest(_message.Message):
    __slots__ = ("data_inicio", "data_fim")
    DATA_INICIO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIM_FIELD_NUMBER: _ClassVar[int]
    data_inicio: _timestamp_pb2.Timestamp
    data_fim: _timestamp_pb2.Timestamp
    def __init__(self, data_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GerarSngpcEnvioResponse(_message.Message):
    __slots__ = ("sngpcEnvio",)
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvio: SngpcEnvio
    def __init__(self, sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ...) -> None: ...

class GerarSngpcInventarioRequest(_message.Message):
    __slots__ = ("data",)
    DATA_FIELD_NUMBER: _ClassVar[int]
    data: _timestamp_pb2.Timestamp
    def __init__(self, data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GerarSngpcInventarioResponse(_message.Message):
    __slots__ = ("sngpcEnvio",)
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvio: SngpcEnvio
    def __init__(self, sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ...) -> None: ...

class TransmitirSngpcEnvioRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class TransmitirSngpcEnvioResponse(_message.Message):
    __slots__ = ("sngpcEnvio",)
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvio: SngpcEnvio
    def __init__(self, sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ...) -> None: ...

class ConsultarSngpcEnvioRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ConsultarSngpcEnvioResponse(_message.Message):
    __slots__ = ("sngpcEnvio",)
    SNGPCENVIO_FIELD_NUMBER: _ClassVar[int]
    sngpcEnvio: SngpcEnvio
    def __init__(self, sngpcEnvio: _Optional[_Union[SngpcEnvio, _Mapping]] = ...) -> None: ...

class BaixarSngpcEnvioRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class BaixarSngpcEnvioResponse(_message.Message):
    __slots__ = ("nome_arquivo", "conteudo")
    NOME_ARQUIVO_FIELD_NUMBER: _ClassVar[int]
    CONTEUDO_FIELD_NUMBER: _ClassVar[int]
    nome_arquivo: str
    conteudo: str
    def __init__(self, nome_arquivo: _Optional[str] = ..., conteudo: _Optional[str] = ...) -> None: ...

class SngpcResumoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SngpcResumoResponse(_message.Message):
    __slots__ = ("movimentos_sem_envio", "movimentos_com_pendencia", "ultimo_envio", "dias_desde_ultimo_envio", "dias_entre_envios", "configuracao_incompleta", "sem_inventario")
    MOVIMENTOS_SEM_ENVIO_FIELD_NUMBER: _ClassVar[int]
    MOVIMENTOS_COM_PENDENCIA_FIELD_NUMBER: _ClassVar[int]
    ULTIMO_ENVIO_FIELD_NUMBER: _ClassVar[int]
    DIAS_DESDE_ULTIMO_ENVIO_FIELD_NUMBER: _ClassVar[int]
    DIAS_ENTRE_ENVIOS_FIELD_NUMBER: _ClassVar[int]
    CONFIGURACAO_INCOMPLETA_FIELD_NUMBER: _ClassVar[int]
    SEM_INVENTARIO_FIELD_NUMBER: _ClassVar[int]
    movimentos_sem_envio: int
    movimentos_com_pendencia: int
    ultimo_envio: SngpcEnvio
    dias_desde_ultimo_envio: int
    dias_entre_envios: int
    configuracao_incompleta: bool
    sem_inventario: bool
    def __init__(self, movimentos_sem_envio: _Optional[int] = ..., movimentos_com_pendencia: _Optional[int] = ..., ultimo_envio: _Optional[_Union[SngpcEnvio, _Mapping]] = ..., dias_desde_ultimo_envio: _Optional[int] = ..., dias_entre_envios: _Optional[int] = ..., configuracao_incompleta: _Optional[bool] = ..., sem_inventario: _Optional[bool] = ...) -> None: ...
