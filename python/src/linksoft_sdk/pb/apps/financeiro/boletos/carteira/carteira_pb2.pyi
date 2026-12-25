import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Carteira(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "nome", "banco_codigo", "banco_nome", "agencia", "agencia_digito", "conta", "conta_digito", "codigo_beneficiario", "convenio", "carteira", "modalidade", "layout_remessa", "caixa_id", "caixa_nome", "nosso_numero_inicial", "especie_doc", "aceite", "juros_mes_percentual", "multa_percentual", "dias_protesto", "dias_baixa", "instrucoes", "local_pagamento", "remover_acentos", "ativo", "ultimo_nosso_numero", "ultima_remessa")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    BANCO_CODIGO_FIELD_NUMBER: _ClassVar[int]
    BANCO_NOME_FIELD_NUMBER: _ClassVar[int]
    AGENCIA_FIELD_NUMBER: _ClassVar[int]
    AGENCIA_DIGITO_FIELD_NUMBER: _ClassVar[int]
    CONTA_FIELD_NUMBER: _ClassVar[int]
    CONTA_DIGITO_FIELD_NUMBER: _ClassVar[int]
    CODIGO_BENEFICIARIO_FIELD_NUMBER: _ClassVar[int]
    CONVENIO_FIELD_NUMBER: _ClassVar[int]
    CARTEIRA_FIELD_NUMBER: _ClassVar[int]
    MODALIDADE_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_REMESSA_FIELD_NUMBER: _ClassVar[int]
    CAIXA_ID_FIELD_NUMBER: _ClassVar[int]
    CAIXA_NOME_FIELD_NUMBER: _ClassVar[int]
    NOSSO_NUMERO_INICIAL_FIELD_NUMBER: _ClassVar[int]
    ESPECIE_DOC_FIELD_NUMBER: _ClassVar[int]
    ACEITE_FIELD_NUMBER: _ClassVar[int]
    JUROS_MES_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    MULTA_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    DIAS_PROTESTO_FIELD_NUMBER: _ClassVar[int]
    DIAS_BAIXA_FIELD_NUMBER: _ClassVar[int]
    INSTRUCOES_FIELD_NUMBER: _ClassVar[int]
    LOCAL_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    REMOVER_ACENTOS_FIELD_NUMBER: _ClassVar[int]
    ATIVO_FIELD_NUMBER: _ClassVar[int]
    ULTIMO_NOSSO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    ULTIMA_REMESSA_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    nome: str
    banco_codigo: str
    banco_nome: str
    agencia: str
    agencia_digito: str
    conta: str
    conta_digito: str
    codigo_beneficiario: str
    convenio: str
    carteira: str
    modalidade: str
    layout_remessa: int
    caixa_id: str
    caixa_nome: str
    nosso_numero_inicial: int
    especie_doc: str
    aceite: bool
    juros_mes_percentual: float
    multa_percentual: float
    dias_protesto: int
    dias_baixa: int
    instrucoes: _containers.RepeatedScalarFieldContainer[str]
    local_pagamento: str
    remover_acentos: bool
    ativo: bool
    ultimo_nosso_numero: int
    ultima_remessa: int
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., nome: _Optional[str] = ..., banco_codigo: _Optional[str] = ..., banco_nome: _Optional[str] = ..., agencia: _Optional[str] = ..., agencia_digito: _Optional[str] = ..., conta: _Optional[str] = ..., conta_digito: _Optional[str] = ..., codigo_beneficiario: _Optional[str] = ..., convenio: _Optional[str] = ..., carteira: _Optional[str] = ..., modalidade: _Optional[str] = ..., layout_remessa: _Optional[int] = ..., caixa_id: _Optional[str] = ..., caixa_nome: _Optional[str] = ..., nosso_numero_inicial: _Optional[int] = ..., especie_doc: _Optional[str] = ..., aceite: _Optional[bool] = ..., juros_mes_percentual: _Optional[float] = ..., multa_percentual: _Optional[float] = ..., dias_protesto: _Optional[int] = ..., dias_baixa: _Optional[int] = ..., instrucoes: _Optional[_Iterable[str]] = ..., local_pagamento: _Optional[str] = ..., remover_acentos: _Optional[bool] = ..., ativo: _Optional[bool] = ..., ultimo_nosso_numero: _Optional[int] = ..., ultima_remessa: _Optional[int] = ...) -> None: ...

class CreateCarteiraRequest(_message.Message):
    __slots__ = ("carteira",)
    CARTEIRA_FIELD_NUMBER: _ClassVar[int]
    carteira: Carteira
    def __init__(self, carteira: _Optional[_Union[Carteira, _Mapping]] = ...) -> None: ...

class CreateCarteiraResponse(_message.Message):
    __slots__ = ("carteira",)
    CARTEIRA_FIELD_NUMBER: _ClassVar[int]
    carteira: Carteira
    def __init__(self, carteira: _Optional[_Union[Carteira, _Mapping]] = ...) -> None: ...

class UpdateCarteiraRequest(_message.Message):
    __slots__ = ("id", "carteira", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    CARTEIRA_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    carteira: Carteira
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., carteira: _Optional[_Union[Carteira, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateCarteiraResponse(_message.Message):
    __slots__ = ("carteira",)
    CARTEIRA_FIELD_NUMBER: _ClassVar[int]
    carteira: Carteira
    def __init__(self, carteira: _Optional[_Union[Carteira, _Mapping]] = ...) -> None: ...

class DeleteCarteiraRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteCarteiraResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCarteiraRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCarteiraResponse(_message.Message):
    __slots__ = ("carteira",)
    CARTEIRA_FIELD_NUMBER: _ClassVar[int]
    carteira: Carteira
    def __init__(self, carteira: _Optional[_Union[Carteira, _Mapping]] = ...) -> None: ...

class ListCarteiraRequest(_message.Message):
    __slots__ = ("ids", "page_size", "page_token", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListCarteiraResponse(_message.Message):
    __slots__ = ("carteiraList", "next_page_token")
    CARTEIRALIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    carteiraList: _containers.RepeatedCompositeFieldContainer[Carteira]
    next_page_token: str
    def __init__(self, carteiraList: _Optional[_Iterable[_Union[Carteira, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class ListBancosRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BancoInfo(_message.Message):
    __slots__ = ("codigo", "nome", "layouts")
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    LAYOUTS_FIELD_NUMBER: _ClassVar[int]
    codigo: str
    nome: str
    layouts: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, codigo: _Optional[str] = ..., nome: _Optional[str] = ..., layouts: _Optional[_Iterable[int]] = ...) -> None: ...

class ListBancosResponse(_message.Message):
    __slots__ = ("bancos",)
    BANCOS_FIELD_NUMBER: _ClassVar[int]
    bancos: _containers.RepeatedCompositeFieldContainer[BancoInfo]
    def __init__(self, bancos: _Optional[_Iterable[_Union[BancoInfo, _Mapping]]] = ...) -> None: ...
