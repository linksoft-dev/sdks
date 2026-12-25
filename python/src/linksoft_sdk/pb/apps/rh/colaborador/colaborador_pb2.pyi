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

class SituacaoColaborador(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_COLABORADOR_UNSPECIFIED: _ClassVar[SituacaoColaborador]
    SITUACAO_COLABORADOR_ATIVO: _ClassVar[SituacaoColaborador]
    SITUACAO_COLABORADOR_DESLIGADO: _ClassVar[SituacaoColaborador]

class VinculoColaborador(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VINCULO_COLABORADOR_UNSPECIFIED: _ClassVar[VinculoColaborador]
    VINCULO_COLABORADOR_CLT: _ClassVar[VinculoColaborador]
    VINCULO_COLABORADOR_ESTAGIO: _ClassVar[VinculoColaborador]
    VINCULO_COLABORADOR_APRENDIZ: _ClassVar[VinculoColaborador]
    VINCULO_COLABORADOR_TEMPORARIO: _ClassVar[VinculoColaborador]
    VINCULO_COLABORADOR_INTERMITENTE: _ClassVar[VinculoColaborador]
    VINCULO_COLABORADOR_PRESTADOR: _ClassVar[VinculoColaborador]
    VINCULO_COLABORADOR_SOCIO: _ClassVar[VinculoColaborador]

class TipoSalario(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_SALARIO_UNSPECIFIED: _ClassVar[TipoSalario]
    TIPO_SALARIO_MENSAL: _ClassVar[TipoSalario]
    TIPO_SALARIO_HORA: _ClassVar[TipoSalario]

class FormaPagamentoColaborador(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FORMA_PAGAMENTO_COLABORADOR_UNSPECIFIED: _ClassVar[FormaPagamentoColaborador]
    FORMA_PAGAMENTO_COLABORADOR_PIX: _ClassVar[FormaPagamentoColaborador]
    FORMA_PAGAMENTO_COLABORADOR_TRANSFERENCIA: _ClassVar[FormaPagamentoColaborador]
    FORMA_PAGAMENTO_COLABORADOR_DINHEIRO: _ClassVar[FormaPagamentoColaborador]
    FORMA_PAGAMENTO_COLABORADOR_CHEQUE: _ClassVar[FormaPagamentoColaborador]
SITUACAO_COLABORADOR_UNSPECIFIED: SituacaoColaborador
SITUACAO_COLABORADOR_ATIVO: SituacaoColaborador
SITUACAO_COLABORADOR_DESLIGADO: SituacaoColaborador
VINCULO_COLABORADOR_UNSPECIFIED: VinculoColaborador
VINCULO_COLABORADOR_CLT: VinculoColaborador
VINCULO_COLABORADOR_ESTAGIO: VinculoColaborador
VINCULO_COLABORADOR_APRENDIZ: VinculoColaborador
VINCULO_COLABORADOR_TEMPORARIO: VinculoColaborador
VINCULO_COLABORADOR_INTERMITENTE: VinculoColaborador
VINCULO_COLABORADOR_PRESTADOR: VinculoColaborador
VINCULO_COLABORADOR_SOCIO: VinculoColaborador
TIPO_SALARIO_UNSPECIFIED: TipoSalario
TIPO_SALARIO_MENSAL: TipoSalario
TIPO_SALARIO_HORA: TipoSalario
FORMA_PAGAMENTO_COLABORADOR_UNSPECIFIED: FormaPagamentoColaborador
FORMA_PAGAMENTO_COLABORADOR_PIX: FormaPagamentoColaborador
FORMA_PAGAMENTO_COLABORADOR_TRANSFERENCIA: FormaPagamentoColaborador
FORMA_PAGAMENTO_COLABORADOR_DINHEIRO: FormaPagamentoColaborador
FORMA_PAGAMENTO_COLABORADOR_CHEQUE: FormaPagamentoColaborador

class Colaborador(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "pessoa_id", "pessoa_nome", "pessoa_cpf", "matricula", "situacao", "ausencia", "vinculo", "data_admissao", "data_demissao", "motivo_demissao", "cargo_id", "cargo_nome", "departamento_id", "departamento_nome", "escala_id", "escala_nome", "escala_inicio", "gestor_id", "gestor_nome", "tipo_salario", "salario", "carga_mensal_horas", "historico_salarial", "registra_ponto", "banco_horas", "adiantamento_percentual", "pagamento", "pis", "ctps_numero", "ctps_serie", "dependentes", "beneficios", "eventos", "obs", "ferias_controle_inicio", "admissao_dia", "demissao_dia")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    PESSOA_NOME_FIELD_NUMBER: _ClassVar[int]
    PESSOA_CPF_FIELD_NUMBER: _ClassVar[int]
    MATRICULA_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    AUSENCIA_FIELD_NUMBER: _ClassVar[int]
    VINCULO_FIELD_NUMBER: _ClassVar[int]
    DATA_ADMISSAO_FIELD_NUMBER: _ClassVar[int]
    DATA_DEMISSAO_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_DEMISSAO_FIELD_NUMBER: _ClassVar[int]
    CARGO_ID_FIELD_NUMBER: _ClassVar[int]
    CARGO_NOME_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_NOME_FIELD_NUMBER: _ClassVar[int]
    ESCALA_ID_FIELD_NUMBER: _ClassVar[int]
    ESCALA_NOME_FIELD_NUMBER: _ClassVar[int]
    ESCALA_INICIO_FIELD_NUMBER: _ClassVar[int]
    GESTOR_ID_FIELD_NUMBER: _ClassVar[int]
    GESTOR_NOME_FIELD_NUMBER: _ClassVar[int]
    TIPO_SALARIO_FIELD_NUMBER: _ClassVar[int]
    SALARIO_FIELD_NUMBER: _ClassVar[int]
    CARGA_MENSAL_HORAS_FIELD_NUMBER: _ClassVar[int]
    HISTORICO_SALARIAL_FIELD_NUMBER: _ClassVar[int]
    REGISTRA_PONTO_FIELD_NUMBER: _ClassVar[int]
    BANCO_HORAS_FIELD_NUMBER: _ClassVar[int]
    ADIANTAMENTO_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    PIS_FIELD_NUMBER: _ClassVar[int]
    CTPS_NUMERO_FIELD_NUMBER: _ClassVar[int]
    CTPS_SERIE_FIELD_NUMBER: _ClassVar[int]
    DEPENDENTES_FIELD_NUMBER: _ClassVar[int]
    BENEFICIOS_FIELD_NUMBER: _ClassVar[int]
    EVENTOS_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    FERIAS_CONTROLE_INICIO_FIELD_NUMBER: _ClassVar[int]
    ADMISSAO_DIA_FIELD_NUMBER: _ClassVar[int]
    DEMISSAO_DIA_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    pessoa_id: str
    pessoa_nome: str
    pessoa_cpf: str
    matricula: str
    situacao: SituacaoColaborador
    ausencia: str
    vinculo: VinculoColaborador
    data_admissao: _timestamp_pb2.Timestamp
    data_demissao: _timestamp_pb2.Timestamp
    motivo_demissao: str
    cargo_id: str
    cargo_nome: str
    departamento_id: str
    departamento_nome: str
    escala_id: str
    escala_nome: str
    escala_inicio: _timestamp_pb2.Timestamp
    gestor_id: str
    gestor_nome: str
    tipo_salario: TipoSalario
    salario: float
    carga_mensal_horas: int
    historico_salarial: _containers.RepeatedCompositeFieldContainer[ReajusteSalarial]
    registra_ponto: bool
    banco_horas: bool
    adiantamento_percentual: float
    pagamento: PagamentoColaborador
    pis: str
    ctps_numero: str
    ctps_serie: str
    dependentes: _containers.RepeatedCompositeFieldContainer[Dependente]
    beneficios: _containers.RepeatedCompositeFieldContainer[BeneficioColaborador]
    eventos: _containers.RepeatedCompositeFieldContainer[EventoColaborador]
    obs: str
    ferias_controle_inicio: _timestamp_pb2.Timestamp
    admissao_dia: str
    demissao_dia: str
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., pessoa_id: _Optional[str] = ..., pessoa_nome: _Optional[str] = ..., pessoa_cpf: _Optional[str] = ..., matricula: _Optional[str] = ..., situacao: _Optional[_Union[SituacaoColaborador, str]] = ..., ausencia: _Optional[str] = ..., vinculo: _Optional[_Union[VinculoColaborador, str]] = ..., data_admissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_demissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., motivo_demissao: _Optional[str] = ..., cargo_id: _Optional[str] = ..., cargo_nome: _Optional[str] = ..., departamento_id: _Optional[str] = ..., departamento_nome: _Optional[str] = ..., escala_id: _Optional[str] = ..., escala_nome: _Optional[str] = ..., escala_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., gestor_id: _Optional[str] = ..., gestor_nome: _Optional[str] = ..., tipo_salario: _Optional[_Union[TipoSalario, str]] = ..., salario: _Optional[float] = ..., carga_mensal_horas: _Optional[int] = ..., historico_salarial: _Optional[_Iterable[_Union[ReajusteSalarial, _Mapping]]] = ..., registra_ponto: _Optional[bool] = ..., banco_horas: _Optional[bool] = ..., adiantamento_percentual: _Optional[float] = ..., pagamento: _Optional[_Union[PagamentoColaborador, _Mapping]] = ..., pis: _Optional[str] = ..., ctps_numero: _Optional[str] = ..., ctps_serie: _Optional[str] = ..., dependentes: _Optional[_Iterable[_Union[Dependente, _Mapping]]] = ..., beneficios: _Optional[_Iterable[_Union[BeneficioColaborador, _Mapping]]] = ..., eventos: _Optional[_Iterable[_Union[EventoColaborador, _Mapping]]] = ..., obs: _Optional[str] = ..., ferias_controle_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., admissao_dia: _Optional[str] = ..., demissao_dia: _Optional[str] = ...) -> None: ...

class PagamentoColaborador(_message.Message):
    __slots__ = ("forma", "chave_pix", "banco", "agencia", "conta")
    FORMA_FIELD_NUMBER: _ClassVar[int]
    CHAVE_PIX_FIELD_NUMBER: _ClassVar[int]
    BANCO_FIELD_NUMBER: _ClassVar[int]
    AGENCIA_FIELD_NUMBER: _ClassVar[int]
    CONTA_FIELD_NUMBER: _ClassVar[int]
    forma: FormaPagamentoColaborador
    chave_pix: str
    banco: str
    agencia: str
    conta: str
    def __init__(self, forma: _Optional[_Union[FormaPagamentoColaborador, str]] = ..., chave_pix: _Optional[str] = ..., banco: _Optional[str] = ..., agencia: _Optional[str] = ..., conta: _Optional[str] = ...) -> None: ...

class ReajusteSalarial(_message.Message):
    __slots__ = ("data", "salario_anterior", "salario_novo", "motivo", "user_name")
    DATA_FIELD_NUMBER: _ClassVar[int]
    SALARIO_ANTERIOR_FIELD_NUMBER: _ClassVar[int]
    SALARIO_NOVO_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    data: _timestamp_pb2.Timestamp
    salario_anterior: float
    salario_novo: float
    motivo: str
    user_name: str
    def __init__(self, data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., salario_anterior: _Optional[float] = ..., salario_novo: _Optional[float] = ..., motivo: _Optional[str] = ..., user_name: _Optional[str] = ...) -> None: ...

class Dependente(_message.Message):
    __slots__ = ("id", "nome", "parentesco", "nascimento", "cpf")
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    PARENTESCO_FIELD_NUMBER: _ClassVar[int]
    NASCIMENTO_FIELD_NUMBER: _ClassVar[int]
    CPF_FIELD_NUMBER: _ClassVar[int]
    id: str
    nome: str
    parentesco: str
    nascimento: _timestamp_pb2.Timestamp
    cpf: str
    def __init__(self, id: _Optional[str] = ..., nome: _Optional[str] = ..., parentesco: _Optional[str] = ..., nascimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., cpf: _Optional[str] = ...) -> None: ...

class BeneficioColaborador(_message.Message):
    __slots__ = ("beneficio_id", "beneficio_nome", "valor")
    BENEFICIO_ID_FIELD_NUMBER: _ClassVar[int]
    BENEFICIO_NOME_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    beneficio_id: str
    beneficio_nome: str
    valor: float
    def __init__(self, beneficio_id: _Optional[str] = ..., beneficio_nome: _Optional[str] = ..., valor: _Optional[float] = ...) -> None: ...

class EventoColaborador(_message.Message):
    __slots__ = ("evento_id", "evento_nome", "valor")
    EVENTO_ID_FIELD_NUMBER: _ClassVar[int]
    EVENTO_NOME_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    evento_id: str
    evento_nome: str
    valor: float
    def __init__(self, evento_id: _Optional[str] = ..., evento_nome: _Optional[str] = ..., valor: _Optional[float] = ...) -> None: ...

class CreateColaboradorRequest(_message.Message):
    __slots__ = ("colaborador",)
    COLABORADOR_FIELD_NUMBER: _ClassVar[int]
    colaborador: Colaborador
    def __init__(self, colaborador: _Optional[_Union[Colaborador, _Mapping]] = ...) -> None: ...

class CreateColaboradorResponse(_message.Message):
    __slots__ = ("colaborador",)
    COLABORADOR_FIELD_NUMBER: _ClassVar[int]
    colaborador: Colaborador
    def __init__(self, colaborador: _Optional[_Union[Colaborador, _Mapping]] = ...) -> None: ...

class UpdateColaboradorRequest(_message.Message):
    __slots__ = ("id", "colaborador", "update_mask", "motivo_reajuste")
    ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_REAJUSTE_FIELD_NUMBER: _ClassVar[int]
    id: str
    colaborador: Colaborador
    update_mask: _metadata_pb2.FieldMask
    motivo_reajuste: str
    def __init__(self, id: _Optional[str] = ..., colaborador: _Optional[_Union[Colaborador, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ..., motivo_reajuste: _Optional[str] = ...) -> None: ...

class UpdateColaboradorResponse(_message.Message):
    __slots__ = ("colaborador",)
    COLABORADOR_FIELD_NUMBER: _ClassVar[int]
    colaborador: Colaborador
    def __init__(self, colaborador: _Optional[_Union[Colaborador, _Mapping]] = ...) -> None: ...

class DeleteColaboradorRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteColaboradorResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetColaboradorRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetColaboradorResponse(_message.Message):
    __slots__ = ("colaborador",)
    COLABORADOR_FIELD_NUMBER: _ClassVar[int]
    colaborador: Colaborador
    def __init__(self, colaborador: _Optional[_Union[Colaborador, _Mapping]] = ...) -> None: ...

class ListColaboradorRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListColaboradorResponse(_message.Message):
    __slots__ = ("colaborador_list",)
    COLABORADOR_LIST_FIELD_NUMBER: _ClassVar[int]
    colaborador_list: _containers.RepeatedCompositeFieldContainer[Colaborador]
    def __init__(self, colaborador_list: _Optional[_Iterable[_Union[Colaborador, _Mapping]]] = ...) -> None: ...
