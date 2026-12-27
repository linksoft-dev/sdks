import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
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

class Situacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_UNSPECIFIED: _ClassVar[Situacao]
    SITUACAO_ATIVO: _ClassVar[Situacao]
    SITUACAO_INATIVO: _ClassVar[Situacao]

class TipoReajuste(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_REAJUSTE_UNSPECIFIED: _ClassVar[TipoReajuste]
    TIPO_REAJUSTE_PERCENTUAL: _ClassVar[TipoReajuste]
    TIPO_REAJUSTE_VALOR: _ClassVar[TipoReajuste]
    TIPO_REAJUSTE_INDICE: _ClassVar[TipoReajuste]

class Indice(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INDICE_UNSPECIFIED: _ClassVar[Indice]
    INDICE_IPCA: _ClassVar[Indice]
    INDICE_IGPM: _ClassVar[Indice]
    INDICE_INPC: _ClassVar[Indice]

class BaseContagem(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BASE_CONTAGEM_UNSPECIFIED: _ClassVar[BaseContagem]
    BASE_CONTAGEM_CONTRATACAO: _ClassVar[BaseContagem]
    BASE_CONTAGEM_ULTIMO_REAJUSTE: _ClassVar[BaseContagem]
    BASE_CONTAGEM_DATA_FIXA: _ClassVar[BaseContagem]

class Arredondamento(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ARREDONDAMENTO_UNSPECIFIED: _ClassVar[Arredondamento]
    ARREDONDAMENTO_CENTAVOS: _ClassVar[Arredondamento]
    ARREDONDAMENTO_REAL_ACIMA: _ClassVar[Arredondamento]
    ARREDONDAMENTO_FINAL_90: _ClassVar[Arredondamento]

class Abrangencia(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ABRANGENCIA_UNSPECIFIED: _ClassVar[Abrangencia]
    ABRANGENCIA_TODOS: _ClassVar[Abrangencia]
    ABRANGENCIA_CRITERIOS: _ClassVar[Abrangencia]
    ABRANGENCIA_MANUAL: _ClassVar[Abrangencia]

class ClientesModo(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CLIENTES_MODO_UNSPECIFIED: _ClassVar[ClientesModo]
    CLIENTES_MODO_TODOS: _ClassVar[ClientesModo]
    CLIENTES_MODO_GRUPOS: _ClassVar[ClientesModo]
    CLIENTES_MODO_LISTA: _ClassVar[ClientesModo]

class ItensModo(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ITENS_MODO_UNSPECIFIED: _ClassVar[ItensModo]
    ITENS_MODO_QUALQUER: _ClassVar[ItensModo]
    ITENS_MODO_TODOS: _ClassVar[ItensModo]

class SituacaoContrato(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_CONTRATO_UNSPECIFIED: _ClassVar[SituacaoContrato]
    SITUACAO_CONTRATO_ATIVO: _ClassVar[SituacaoContrato]
    SITUACAO_CONTRATO_SUSPENSO: _ClassVar[SituacaoContrato]
    SITUACAO_CONTRATO_EM_ATRASO: _ClassVar[SituacaoContrato]

class ItensAlvo(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ITENS_ALVO_UNSPECIFIED: _ClassVar[ItensAlvo]
    ITENS_ALVO_TODOS: _ClassVar[ItensAlvo]
    ITENS_ALVO_FILTRADOS: _ClassVar[ItensAlvo]
    ITENS_ALVO_POR_ITEM: _ClassVar[ItensAlvo]

class Canal(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CANAL_UNSPECIFIED: _ClassVar[Canal]
    CANAL_EMAIL: _ClassVar[Canal]
    CANAL_WHATSAPP: _ClassVar[Canal]
SITUACAO_UNSPECIFIED: Situacao
SITUACAO_ATIVO: Situacao
SITUACAO_INATIVO: Situacao
TIPO_REAJUSTE_UNSPECIFIED: TipoReajuste
TIPO_REAJUSTE_PERCENTUAL: TipoReajuste
TIPO_REAJUSTE_VALOR: TipoReajuste
TIPO_REAJUSTE_INDICE: TipoReajuste
INDICE_UNSPECIFIED: Indice
INDICE_IPCA: Indice
INDICE_IGPM: Indice
INDICE_INPC: Indice
BASE_CONTAGEM_UNSPECIFIED: BaseContagem
BASE_CONTAGEM_CONTRATACAO: BaseContagem
BASE_CONTAGEM_ULTIMO_REAJUSTE: BaseContagem
BASE_CONTAGEM_DATA_FIXA: BaseContagem
ARREDONDAMENTO_UNSPECIFIED: Arredondamento
ARREDONDAMENTO_CENTAVOS: Arredondamento
ARREDONDAMENTO_REAL_ACIMA: Arredondamento
ARREDONDAMENTO_FINAL_90: Arredondamento
ABRANGENCIA_UNSPECIFIED: Abrangencia
ABRANGENCIA_TODOS: Abrangencia
ABRANGENCIA_CRITERIOS: Abrangencia
ABRANGENCIA_MANUAL: Abrangencia
CLIENTES_MODO_UNSPECIFIED: ClientesModo
CLIENTES_MODO_TODOS: ClientesModo
CLIENTES_MODO_GRUPOS: ClientesModo
CLIENTES_MODO_LISTA: ClientesModo
ITENS_MODO_UNSPECIFIED: ItensModo
ITENS_MODO_QUALQUER: ItensModo
ITENS_MODO_TODOS: ItensModo
SITUACAO_CONTRATO_UNSPECIFIED: SituacaoContrato
SITUACAO_CONTRATO_ATIVO: SituacaoContrato
SITUACAO_CONTRATO_SUSPENSO: SituacaoContrato
SITUACAO_CONTRATO_EM_ATRASO: SituacaoContrato
ITENS_ALVO_UNSPECIFIED: ItensAlvo
ITENS_ALVO_TODOS: ItensAlvo
ITENS_ALVO_FILTRADOS: ItensAlvo
ITENS_ALVO_POR_ITEM: ItensAlvo
CANAL_UNSPECIFIED: Canal
CANAL_EMAIL: Canal
CANAL_WHATSAPP: Canal

class Ref(_message.Message):
    __slots__ = ("id", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class ContratoRef(_message.Message):
    __slots__ = ("person_id", "number", "person_name", "value")
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    PERSON_NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    person_id: str
    number: str
    person_name: str
    value: float
    def __init__(self, person_id: _Optional[str] = ..., number: _Optional[str] = ..., person_name: _Optional[str] = ..., value: _Optional[float] = ...) -> None: ...

class PercentualItem(_message.Message):
    __slots__ = ("item_id", "name", "percentual")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    item_id: str
    name: str
    percentual: float
    def __init__(self, item_id: _Optional[str] = ..., name: _Optional[str] = ..., percentual: _Optional[float] = ...) -> None: ...

class Criterios(_message.Message):
    __slots__ = ("tags", "clientes_modo", "grupos_clientes", "clientes", "itens_modo", "itens", "meses_sem_reajuste", "valor_min", "valor_max", "situacoes")
    TAGS_FIELD_NUMBER: _ClassVar[int]
    CLIENTES_MODO_FIELD_NUMBER: _ClassVar[int]
    GRUPOS_CLIENTES_FIELD_NUMBER: _ClassVar[int]
    CLIENTES_FIELD_NUMBER: _ClassVar[int]
    ITENS_MODO_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    MESES_SEM_REAJUSTE_FIELD_NUMBER: _ClassVar[int]
    VALOR_MIN_FIELD_NUMBER: _ClassVar[int]
    VALOR_MAX_FIELD_NUMBER: _ClassVar[int]
    SITUACOES_FIELD_NUMBER: _ClassVar[int]
    tags: _containers.RepeatedScalarFieldContainer[str]
    clientes_modo: ClientesModo
    grupos_clientes: _containers.RepeatedCompositeFieldContainer[Ref]
    clientes: _containers.RepeatedCompositeFieldContainer[Ref]
    itens_modo: ItensModo
    itens: _containers.RepeatedCompositeFieldContainer[Ref]
    meses_sem_reajuste: int
    valor_min: float
    valor_max: float
    situacoes: _containers.RepeatedScalarFieldContainer[SituacaoContrato]
    def __init__(self, tags: _Optional[_Iterable[str]] = ..., clientes_modo: _Optional[_Union[ClientesModo, str]] = ..., grupos_clientes: _Optional[_Iterable[_Union[Ref, _Mapping]]] = ..., clientes: _Optional[_Iterable[_Union[Ref, _Mapping]]] = ..., itens_modo: _Optional[_Union[ItensModo, str]] = ..., itens: _Optional[_Iterable[_Union[Ref, _Mapping]]] = ..., meses_sem_reajuste: _Optional[int] = ..., valor_min: _Optional[float] = ..., valor_max: _Optional[float] = ..., situacoes: _Optional[_Iterable[_Union[SituacaoContrato, str]]] = ...) -> None: ...

class ReadjustmentPlan(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "name", "situacao", "tipo", "valor", "intervalo_meses", "dias_aviso", "padrao", "canais", "email_integration_id", "whatsapp_integration_id", "indice", "adicional", "base_contagem", "dia_fixo", "mes_fixo", "teto", "arredondamento", "abrangencia", "criterios", "contratos", "excluidos", "itens_alvo", "percentuais_itens", "email_template_id", "whatsapp_template_id", "lembrete", "aprovacao", "pular_em_atraso")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    INTERVALO_MESES_FIELD_NUMBER: _ClassVar[int]
    DIAS_AVISO_FIELD_NUMBER: _ClassVar[int]
    PADRAO_FIELD_NUMBER: _ClassVar[int]
    CANAIS_FIELD_NUMBER: _ClassVar[int]
    EMAIL_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    INDICE_FIELD_NUMBER: _ClassVar[int]
    ADICIONAL_FIELD_NUMBER: _ClassVar[int]
    BASE_CONTAGEM_FIELD_NUMBER: _ClassVar[int]
    DIA_FIXO_FIELD_NUMBER: _ClassVar[int]
    MES_FIXO_FIELD_NUMBER: _ClassVar[int]
    TETO_FIELD_NUMBER: _ClassVar[int]
    ARREDONDAMENTO_FIELD_NUMBER: _ClassVar[int]
    ABRANGENCIA_FIELD_NUMBER: _ClassVar[int]
    CRITERIOS_FIELD_NUMBER: _ClassVar[int]
    CONTRATOS_FIELD_NUMBER: _ClassVar[int]
    EXCLUIDOS_FIELD_NUMBER: _ClassVar[int]
    ITENS_ALVO_FIELD_NUMBER: _ClassVar[int]
    PERCENTUAIS_ITENS_FIELD_NUMBER: _ClassVar[int]
    EMAIL_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    LEMBRETE_FIELD_NUMBER: _ClassVar[int]
    APROVACAO_FIELD_NUMBER: _ClassVar[int]
    PULAR_EM_ATRASO_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    name: str
    situacao: Situacao
    tipo: TipoReajuste
    valor: float
    intervalo_meses: int
    dias_aviso: int
    padrao: bool
    canais: _containers.RepeatedScalarFieldContainer[Canal]
    email_integration_id: str
    whatsapp_integration_id: str
    indice: Indice
    adicional: float
    base_contagem: BaseContagem
    dia_fixo: int
    mes_fixo: int
    teto: float
    arredondamento: Arredondamento
    abrangencia: Abrangencia
    criterios: Criterios
    contratos: _containers.RepeatedCompositeFieldContainer[ContratoRef]
    excluidos: _containers.RepeatedCompositeFieldContainer[ContratoRef]
    itens_alvo: ItensAlvo
    percentuais_itens: _containers.RepeatedCompositeFieldContainer[PercentualItem]
    email_template_id: str
    whatsapp_template_id: str
    lembrete: bool
    aprovacao: bool
    pular_em_atraso: bool
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., name: _Optional[str] = ..., situacao: _Optional[_Union[Situacao, str]] = ..., tipo: _Optional[_Union[TipoReajuste, str]] = ..., valor: _Optional[float] = ..., intervalo_meses: _Optional[int] = ..., dias_aviso: _Optional[int] = ..., padrao: _Optional[bool] = ..., canais: _Optional[_Iterable[_Union[Canal, str]]] = ..., email_integration_id: _Optional[str] = ..., whatsapp_integration_id: _Optional[str] = ..., indice: _Optional[_Union[Indice, str]] = ..., adicional: _Optional[float] = ..., base_contagem: _Optional[_Union[BaseContagem, str]] = ..., dia_fixo: _Optional[int] = ..., mes_fixo: _Optional[int] = ..., teto: _Optional[float] = ..., arredondamento: _Optional[_Union[Arredondamento, str]] = ..., abrangencia: _Optional[_Union[Abrangencia, str]] = ..., criterios: _Optional[_Union[Criterios, _Mapping]] = ..., contratos: _Optional[_Iterable[_Union[ContratoRef, _Mapping]]] = ..., excluidos: _Optional[_Iterable[_Union[ContratoRef, _Mapping]]] = ..., itens_alvo: _Optional[_Union[ItensAlvo, str]] = ..., percentuais_itens: _Optional[_Iterable[_Union[PercentualItem, _Mapping]]] = ..., email_template_id: _Optional[str] = ..., whatsapp_template_id: _Optional[str] = ..., lembrete: _Optional[bool] = ..., aprovacao: _Optional[bool] = ..., pular_em_atraso: _Optional[bool] = ...) -> None: ...

class CreateReadjustmentPlanRequest(_message.Message):
    __slots__ = ("readjustment_plan",)
    READJUSTMENT_PLAN_FIELD_NUMBER: _ClassVar[int]
    readjustment_plan: ReadjustmentPlan
    def __init__(self, readjustment_plan: _Optional[_Union[ReadjustmentPlan, _Mapping]] = ...) -> None: ...

class CreateReadjustmentPlanResponse(_message.Message):
    __slots__ = ("readjustment_plan",)
    READJUSTMENT_PLAN_FIELD_NUMBER: _ClassVar[int]
    readjustment_plan: ReadjustmentPlan
    def __init__(self, readjustment_plan: _Optional[_Union[ReadjustmentPlan, _Mapping]] = ...) -> None: ...

class UpdateReadjustmentPlanRequest(_message.Message):
    __slots__ = ("id", "readjustment_plan", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    READJUSTMENT_PLAN_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    readjustment_plan: ReadjustmentPlan
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., readjustment_plan: _Optional[_Union[ReadjustmentPlan, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateReadjustmentPlanResponse(_message.Message):
    __slots__ = ("readjustment_plan",)
    READJUSTMENT_PLAN_FIELD_NUMBER: _ClassVar[int]
    readjustment_plan: ReadjustmentPlan
    def __init__(self, readjustment_plan: _Optional[_Union[ReadjustmentPlan, _Mapping]] = ...) -> None: ...

class DeleteReadjustmentPlanRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteReadjustmentPlanResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetReadjustmentPlanRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetReadjustmentPlanResponse(_message.Message):
    __slots__ = ("readjustment_plan",)
    READJUSTMENT_PLAN_FIELD_NUMBER: _ClassVar[int]
    readjustment_plan: ReadjustmentPlan
    def __init__(self, readjustment_plan: _Optional[_Union[ReadjustmentPlan, _Mapping]] = ...) -> None: ...

class ListReadjustmentPlanRequest(_message.Message):
    __slots__ = ("ids", "name", "readjustment_plan", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    READJUSTMENT_PLAN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    name: str
    readjustment_plan: ReadjustmentPlan
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., name: _Optional[str] = ..., readjustment_plan: _Optional[_Union[ReadjustmentPlan, _Mapping]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListReadjustmentPlanResponse(_message.Message):
    __slots__ = ("readjustment_plan_list",)
    READJUSTMENT_PLAN_LIST_FIELD_NUMBER: _ClassVar[int]
    readjustment_plan_list: _containers.RepeatedCompositeFieldContainer[ReadjustmentPlan]
    def __init__(self, readjustment_plan_list: _Optional[_Iterable[_Union[ReadjustmentPlan, _Mapping]]] = ...) -> None: ...
