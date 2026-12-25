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

class Periodicidade(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PERIODICIDADE_UNSPECIFIED: _ClassVar[Periodicidade]
    PERIODICIDADE_DIARIA: _ClassVar[Periodicidade]
    PERIODICIDADE_SEMANAL: _ClassVar[Periodicidade]
    PERIODICIDADE_MENSAL: _ClassVar[Periodicidade]

class Canal(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CANAL_UNSPECIFIED: _ClassVar[Canal]
    CANAL_EMAIL: _ClassVar[Canal]
    CANAL_WHATSAPP: _ClassVar[Canal]
SITUACAO_UNSPECIFIED: Situacao
SITUACAO_ATIVO: Situacao
SITUACAO_INATIVO: Situacao
PERIODICIDADE_UNSPECIFIED: Periodicidade
PERIODICIDADE_DIARIA: Periodicidade
PERIODICIDADE_SEMANAL: Periodicidade
PERIODICIDADE_MENSAL: Periodicidade
CANAL_UNSPECIFIED: Canal
CANAL_EMAIL: Canal
CANAL_WHATSAPP: Canal

class ReportPlan(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "name", "situacao", "relatorio", "periodicidade", "dia_da_semana", "dia_do_mes", "hora", "pular_fim_de_semana", "filtro", "canais", "email_integration_id", "whatsapp_integration_id", "email_template_id", "whatsapp_template_id", "ultimo_envio", "ultimo_periodo", "ultimos_enviados", "ultimas_falhas", "ultimo_resultado")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    RELATORIO_FIELD_NUMBER: _ClassVar[int]
    PERIODICIDADE_FIELD_NUMBER: _ClassVar[int]
    DIA_DA_SEMANA_FIELD_NUMBER: _ClassVar[int]
    DIA_DO_MES_FIELD_NUMBER: _ClassVar[int]
    HORA_FIELD_NUMBER: _ClassVar[int]
    PULAR_FIM_DE_SEMANA_FIELD_NUMBER: _ClassVar[int]
    FILTRO_FIELD_NUMBER: _ClassVar[int]
    CANAIS_FIELD_NUMBER: _ClassVar[int]
    EMAIL_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    ULTIMO_ENVIO_FIELD_NUMBER: _ClassVar[int]
    ULTIMO_PERIODO_FIELD_NUMBER: _ClassVar[int]
    ULTIMOS_ENVIADOS_FIELD_NUMBER: _ClassVar[int]
    ULTIMAS_FALHAS_FIELD_NUMBER: _ClassVar[int]
    ULTIMO_RESULTADO_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    name: str
    situacao: Situacao
    relatorio: str
    periodicidade: Periodicidade
    dia_da_semana: int
    dia_do_mes: int
    hora: int
    pular_fim_de_semana: bool
    filtro: _filter_pb2.Filter
    canais: _containers.RepeatedScalarFieldContainer[Canal]
    email_integration_id: str
    whatsapp_integration_id: str
    email_template_id: str
    whatsapp_template_id: str
    ultimo_envio: _timestamp_pb2.Timestamp
    ultimo_periodo: str
    ultimos_enviados: int
    ultimas_falhas: int
    ultimo_resultado: str
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., name: _Optional[str] = ..., situacao: _Optional[_Union[Situacao, str]] = ..., relatorio: _Optional[str] = ..., periodicidade: _Optional[_Union[Periodicidade, str]] = ..., dia_da_semana: _Optional[int] = ..., dia_do_mes: _Optional[int] = ..., hora: _Optional[int] = ..., pular_fim_de_semana: _Optional[bool] = ..., filtro: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., canais: _Optional[_Iterable[_Union[Canal, str]]] = ..., email_integration_id: _Optional[str] = ..., whatsapp_integration_id: _Optional[str] = ..., email_template_id: _Optional[str] = ..., whatsapp_template_id: _Optional[str] = ..., ultimo_envio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., ultimo_periodo: _Optional[str] = ..., ultimos_enviados: _Optional[int] = ..., ultimas_falhas: _Optional[int] = ..., ultimo_resultado: _Optional[str] = ...) -> None: ...

class CreateReportPlanRequest(_message.Message):
    __slots__ = ("report_plan",)
    REPORT_PLAN_FIELD_NUMBER: _ClassVar[int]
    report_plan: ReportPlan
    def __init__(self, report_plan: _Optional[_Union[ReportPlan, _Mapping]] = ...) -> None: ...

class CreateReportPlanResponse(_message.Message):
    __slots__ = ("report_plan",)
    REPORT_PLAN_FIELD_NUMBER: _ClassVar[int]
    report_plan: ReportPlan
    def __init__(self, report_plan: _Optional[_Union[ReportPlan, _Mapping]] = ...) -> None: ...

class UpdateReportPlanRequest(_message.Message):
    __slots__ = ("id", "report_plan", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    REPORT_PLAN_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    report_plan: ReportPlan
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., report_plan: _Optional[_Union[ReportPlan, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateReportPlanResponse(_message.Message):
    __slots__ = ("report_plan",)
    REPORT_PLAN_FIELD_NUMBER: _ClassVar[int]
    report_plan: ReportPlan
    def __init__(self, report_plan: _Optional[_Union[ReportPlan, _Mapping]] = ...) -> None: ...

class DeleteReportPlanRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteReportPlanResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetReportPlanRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetReportPlanResponse(_message.Message):
    __slots__ = ("report_plan",)
    REPORT_PLAN_FIELD_NUMBER: _ClassVar[int]
    report_plan: ReportPlan
    def __init__(self, report_plan: _Optional[_Union[ReportPlan, _Mapping]] = ...) -> None: ...

class ListReportPlanRequest(_message.Message):
    __slots__ = ("ids", "name", "report_plan", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    REPORT_PLAN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    name: str
    report_plan: ReportPlan
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., name: _Optional[str] = ..., report_plan: _Optional[_Union[ReportPlan, _Mapping]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListReportPlanResponse(_message.Message):
    __slots__ = ("report_plan_list",)
    REPORT_PLAN_LIST_FIELD_NUMBER: _ClassVar[int]
    report_plan_list: _containers.RepeatedCompositeFieldContainer[ReportPlan]
    def __init__(self, report_plan_list: _Optional[_Iterable[_Union[ReportPlan, _Mapping]]] = ...) -> None: ...

class RelatoriosRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RelatorioDisponivel(_message.Message):
    __slots__ = ("chave", "nome", "descricao", "evento")
    CHAVE_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    EVENTO_FIELD_NUMBER: _ClassVar[int]
    chave: str
    nome: str
    descricao: str
    evento: str
    def __init__(self, chave: _Optional[str] = ..., nome: _Optional[str] = ..., descricao: _Optional[str] = ..., evento: _Optional[str] = ...) -> None: ...

class RelatoriosResponse(_message.Message):
    __slots__ = ("relatorios",)
    RELATORIOS_FIELD_NUMBER: _ClassVar[int]
    relatorios: _containers.RepeatedCompositeFieldContainer[RelatorioDisponivel]
    def __init__(self, relatorios: _Optional[_Iterable[_Union[RelatorioDisponivel, _Mapping]]] = ...) -> None: ...

class SimulaReportPlanRequest(_message.Message):
    __slots__ = ("report_plan",)
    REPORT_PLAN_FIELD_NUMBER: _ClassVar[int]
    report_plan: ReportPlan
    def __init__(self, report_plan: _Optional[_Union[ReportPlan, _Mapping]] = ...) -> None: ...

class SimulaDestinatario(_message.Message):
    __slots__ = ("pessoa_id", "nome", "emails", "telefones")
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    EMAILS_FIELD_NUMBER: _ClassVar[int]
    TELEFONES_FIELD_NUMBER: _ClassVar[int]
    pessoa_id: str
    nome: str
    emails: _containers.RepeatedScalarFieldContainer[str]
    telefones: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, pessoa_id: _Optional[str] = ..., nome: _Optional[str] = ..., emails: _Optional[_Iterable[str]] = ..., telefones: _Optional[_Iterable[str]] = ...) -> None: ...

class SimulaReportPlanResponse(_message.Message):
    __slots__ = ("periodo_inicio", "periodo_fim", "periodo", "proximo_envio", "total_destinatarios", "sem_contato", "destinatarios", "limite_excedido", "assunto", "conteudo")
    PERIODO_INICIO_FIELD_NUMBER: _ClassVar[int]
    PERIODO_FIM_FIELD_NUMBER: _ClassVar[int]
    PERIODO_FIELD_NUMBER: _ClassVar[int]
    PROXIMO_ENVIO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DESTINATARIOS_FIELD_NUMBER: _ClassVar[int]
    SEM_CONTATO_FIELD_NUMBER: _ClassVar[int]
    DESTINATARIOS_FIELD_NUMBER: _ClassVar[int]
    LIMITE_EXCEDIDO_FIELD_NUMBER: _ClassVar[int]
    ASSUNTO_FIELD_NUMBER: _ClassVar[int]
    CONTEUDO_FIELD_NUMBER: _ClassVar[int]
    periodo_inicio: _timestamp_pb2.Timestamp
    periodo_fim: _timestamp_pb2.Timestamp
    periodo: str
    proximo_envio: _timestamp_pb2.Timestamp
    total_destinatarios: int
    sem_contato: int
    destinatarios: _containers.RepeatedCompositeFieldContainer[SimulaDestinatario]
    limite_excedido: bool
    assunto: str
    conteudo: str
    def __init__(self, periodo_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., periodo_fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., periodo: _Optional[str] = ..., proximo_envio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., total_destinatarios: _Optional[int] = ..., sem_contato: _Optional[int] = ..., destinatarios: _Optional[_Iterable[_Union[SimulaDestinatario, _Mapping]]] = ..., limite_excedido: _Optional[bool] = ..., assunto: _Optional[str] = ..., conteudo: _Optional[str] = ...) -> None: ...

class EnviaReportPlanRequest(_message.Message):
    __slots__ = ("id", "forcar")
    ID_FIELD_NUMBER: _ClassVar[int]
    FORCAR_FIELD_NUMBER: _ClassVar[int]
    id: str
    forcar: bool
    def __init__(self, id: _Optional[str] = ..., forcar: _Optional[bool] = ...) -> None: ...

class EnviaReportPlanResponse(_message.Message):
    __slots__ = ("enviados", "falhas", "sem_contato", "periodo", "resultado")
    ENVIADOS_FIELD_NUMBER: _ClassVar[int]
    FALHAS_FIELD_NUMBER: _ClassVar[int]
    SEM_CONTATO_FIELD_NUMBER: _ClassVar[int]
    PERIODO_FIELD_NUMBER: _ClassVar[int]
    RESULTADO_FIELD_NUMBER: _ClassVar[int]
    enviados: int
    falhas: int
    sem_contato: int
    periodo: str
    resultado: str
    def __init__(self, enviados: _Optional[int] = ..., falhas: _Optional[int] = ..., sem_contato: _Optional[int] = ..., periodo: _Optional[str] = ..., resultado: _Optional[str] = ...) -> None: ...
