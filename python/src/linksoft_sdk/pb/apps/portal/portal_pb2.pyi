import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.apps.filemanager import filemanager_pb2 as _filemanager_pb2
from linksoft_sdk.pb.apps.config import config_pb2 as _config_pb2
from linksoft_sdk.pb.apps.agenda.event import event_pb2 as _event_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TrackMyAccessRequest(_message.Message):
    __slots__ = ("installed_app", "platform", "notifications_allowed")
    INSTALLED_APP_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATIONS_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    installed_app: bool
    platform: str
    notifications_allowed: bool
    def __init__(self, installed_app: _Optional[bool] = ..., platform: _Optional[str] = ..., notifications_allowed: _Optional[bool] = ...) -> None: ...

class TrackMyAccessResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PortalUsageDashboardRequest(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    def __init__(self, to: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., **kwargs) -> None: ...

class PortalUsageDashboardResponse(_message.Message):
    __slots__ = ("totals", "by_day", "by_platform", "top_users")
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    BY_DAY_FIELD_NUMBER: _ClassVar[int]
    BY_PLATFORM_FIELD_NUMBER: _ClassVar[int]
    TOP_USERS_FIELD_NUMBER: _ClassVar[int]
    totals: PortalUsageTotals
    by_day: _containers.RepeatedCompositeFieldContainer[PortalUsageGroup]
    by_platform: _containers.RepeatedCompositeFieldContainer[PortalUsageGroup]
    top_users: _containers.RepeatedCompositeFieldContainer[PortalUsageGroup]
    def __init__(self, totals: _Optional[_Union[PortalUsageTotals, _Mapping]] = ..., by_day: _Optional[_Iterable[_Union[PortalUsageGroup, _Mapping]]] = ..., by_platform: _Optional[_Iterable[_Union[PortalUsageGroup, _Mapping]]] = ..., top_users: _Optional[_Iterable[_Union[PortalUsageGroup, _Mapping]]] = ...) -> None: ...

class PortalUsageTotals(_message.Message):
    __slots__ = ("accesses", "users", "app_accesses", "app_users", "notification_users")
    ACCESSES_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    APP_ACCESSES_FIELD_NUMBER: _ClassVar[int]
    APP_USERS_FIELD_NUMBER: _ClassVar[int]
    NOTIFICATION_USERS_FIELD_NUMBER: _ClassVar[int]
    accesses: int
    users: int
    app_accesses: int
    app_users: int
    notification_users: int
    def __init__(self, accesses: _Optional[int] = ..., users: _Optional[int] = ..., app_accesses: _Optional[int] = ..., app_users: _Optional[int] = ..., notification_users: _Optional[int] = ...) -> None: ...

class PortalUsageGroup(_message.Message):
    __slots__ = ("key", "label", "accesses", "users", "app_accesses", "last_access")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    ACCESSES_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    APP_ACCESSES_FIELD_NUMBER: _ClassVar[int]
    LAST_ACCESS_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    accesses: int
    users: int
    app_accesses: int
    last_access: _timestamp_pb2.Timestamp
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., accesses: _Optional[int] = ..., users: _Optional[int] = ..., app_accesses: _Optional[int] = ..., last_access: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class PortalLoginRequest(_message.Message):
    __slots__ = ("org_id", "email", "password", "cpf_cnpj", "captcha_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    CAPTCHA_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    email: str
    password: str
    cpf_cnpj: str
    captcha_token: str
    def __init__(self, org_id: _Optional[str] = ..., email: _Optional[str] = ..., password: _Optional[str] = ..., cpf_cnpj: _Optional[str] = ..., captcha_token: _Optional[str] = ...) -> None: ...

class PortalLoginResponse(_message.Message):
    __slots__ = ("token", "user")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    USER_FIELD_NUMBER: _ClassVar[int]
    token: str
    user: PortalUserInfo
    def __init__(self, token: _Optional[str] = ..., user: _Optional[_Union[PortalUserInfo, _Mapping]] = ...) -> None: ...

class PortalRegisterRequest(_message.Message):
    __slots__ = ("org_id", "name", "email", "password", "cpf_cnpj", "phone", "captcha_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    CAPTCHA_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    name: str
    email: str
    password: str
    cpf_cnpj: str
    phone: str
    captcha_token: str
    def __init__(self, org_id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., password: _Optional[str] = ..., cpf_cnpj: _Optional[str] = ..., phone: _Optional[str] = ..., captcha_token: _Optional[str] = ...) -> None: ...

class PortalRegisterResponse(_message.Message):
    __slots__ = ("message", "user")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    USER_FIELD_NUMBER: _ClassVar[int]
    message: str
    user: PortalUserInfo
    def __init__(self, message: _Optional[str] = ..., user: _Optional[_Union[PortalUserInfo, _Mapping]] = ...) -> None: ...

class PortalForgotPasswordRequest(_message.Message):
    __slots__ = ("org_id", "email")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    email: str
    def __init__(self, org_id: _Optional[str] = ..., email: _Optional[str] = ...) -> None: ...

class PortalForgotPasswordResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class PortalResetPasswordRequest(_message.Message):
    __slots__ = ("token", "new_password")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    NEW_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    token: str
    new_password: str
    def __init__(self, token: _Optional[str] = ..., new_password: _Optional[str] = ...) -> None: ...

class PortalResetPasswordResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class GetPortalPublicConfigRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class GetPortalPublicConfigResponse(_message.Message):
    __slots__ = ("enabled", "allow_self_registration", "require_manual_approval", "branding_app_name", "branding_logo_url", "branding_primary_color", "branding_secondary_color", "login_message", "hide_orders", "hide_service_orders", "hide_contracts", "hide_carteirinha", "hide_finance", "hide_authorizations", "hide_receipts", "hide_support", "hide_scheduling", "hide_fleet", "hide_quotes", "allow_service_order_request", "hide_orders_history", "hide_service_orders_history", "hide_contracts_history", "hide_carteirinha_history", "hide_authorizations_history", "hide_receipts_history", "history_recent_count", "payout_after_attendance", "carteirinha_name", "authorizations_name", "social_links", "partnerships_name", "carteirinha_background_url", "hide_platform_brand", "title_bar_background_color", "title_bar_text_color", "install_mode", "allow_daily_report", "daily_reports_enabled", "google_analytics_id", "carteirinha_terms")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    ALLOW_SELF_REGISTRATION_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_MANUAL_APPROVAL_FIELD_NUMBER: _ClassVar[int]
    BRANDING_APP_NAME_FIELD_NUMBER: _ClassVar[int]
    BRANDING_LOGO_URL_FIELD_NUMBER: _ClassVar[int]
    BRANDING_PRIMARY_COLOR_FIELD_NUMBER: _ClassVar[int]
    BRANDING_SECONDARY_COLOR_FIELD_NUMBER: _ClassVar[int]
    LOGIN_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    HIDE_ORDERS_FIELD_NUMBER: _ClassVar[int]
    HIDE_SERVICE_ORDERS_FIELD_NUMBER: _ClassVar[int]
    HIDE_CONTRACTS_FIELD_NUMBER: _ClassVar[int]
    HIDE_CARTEIRINHA_FIELD_NUMBER: _ClassVar[int]
    HIDE_FINANCE_FIELD_NUMBER: _ClassVar[int]
    HIDE_AUTHORIZATIONS_FIELD_NUMBER: _ClassVar[int]
    HIDE_RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    HIDE_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    HIDE_SCHEDULING_FIELD_NUMBER: _ClassVar[int]
    HIDE_FLEET_FIELD_NUMBER: _ClassVar[int]
    HIDE_QUOTES_FIELD_NUMBER: _ClassVar[int]
    ALLOW_SERVICE_ORDER_REQUEST_FIELD_NUMBER: _ClassVar[int]
    HIDE_ORDERS_HISTORY_FIELD_NUMBER: _ClassVar[int]
    HIDE_SERVICE_ORDERS_HISTORY_FIELD_NUMBER: _ClassVar[int]
    HIDE_CONTRACTS_HISTORY_FIELD_NUMBER: _ClassVar[int]
    HIDE_CARTEIRINHA_HISTORY_FIELD_NUMBER: _ClassVar[int]
    HIDE_AUTHORIZATIONS_HISTORY_FIELD_NUMBER: _ClassVar[int]
    HIDE_RECEIPTS_HISTORY_FIELD_NUMBER: _ClassVar[int]
    HISTORY_RECENT_COUNT_FIELD_NUMBER: _ClassVar[int]
    PAYOUT_AFTER_ATTENDANCE_FIELD_NUMBER: _ClassVar[int]
    CARTEIRINHA_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZATIONS_NAME_FIELD_NUMBER: _ClassVar[int]
    SOCIAL_LINKS_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIPS_NAME_FIELD_NUMBER: _ClassVar[int]
    CARTEIRINHA_BACKGROUND_URL_FIELD_NUMBER: _ClassVar[int]
    HIDE_PLATFORM_BRAND_FIELD_NUMBER: _ClassVar[int]
    TITLE_BAR_BACKGROUND_COLOR_FIELD_NUMBER: _ClassVar[int]
    TITLE_BAR_TEXT_COLOR_FIELD_NUMBER: _ClassVar[int]
    INSTALL_MODE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DAILY_REPORT_FIELD_NUMBER: _ClassVar[int]
    DAILY_REPORTS_ENABLED_FIELD_NUMBER: _ClassVar[int]
    GOOGLE_ANALYTICS_ID_FIELD_NUMBER: _ClassVar[int]
    CARTEIRINHA_TERMS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    allow_self_registration: bool
    require_manual_approval: bool
    branding_app_name: str
    branding_logo_url: str
    branding_primary_color: str
    branding_secondary_color: str
    login_message: str
    hide_orders: bool
    hide_service_orders: bool
    hide_contracts: bool
    hide_carteirinha: bool
    hide_finance: bool
    hide_authorizations: bool
    hide_receipts: bool
    hide_support: bool
    hide_scheduling: bool
    hide_fleet: bool
    hide_quotes: bool
    allow_service_order_request: bool
    hide_orders_history: bool
    hide_service_orders_history: bool
    hide_contracts_history: bool
    hide_carteirinha_history: bool
    hide_authorizations_history: bool
    hide_receipts_history: bool
    history_recent_count: int
    payout_after_attendance: bool
    carteirinha_name: str
    authorizations_name: str
    social_links: PortalSocialLinks
    partnerships_name: str
    carteirinha_background_url: str
    hide_platform_brand: bool
    title_bar_background_color: str
    title_bar_text_color: str
    install_mode: _config_pb2.PortalInstallMode
    allow_daily_report: bool
    daily_reports_enabled: bool
    google_analytics_id: str
    carteirinha_terms: str
    def __init__(self, enabled: _Optional[bool] = ..., allow_self_registration: _Optional[bool] = ..., require_manual_approval: _Optional[bool] = ..., branding_app_name: _Optional[str] = ..., branding_logo_url: _Optional[str] = ..., branding_primary_color: _Optional[str] = ..., branding_secondary_color: _Optional[str] = ..., login_message: _Optional[str] = ..., hide_orders: _Optional[bool] = ..., hide_service_orders: _Optional[bool] = ..., hide_contracts: _Optional[bool] = ..., hide_carteirinha: _Optional[bool] = ..., hide_finance: _Optional[bool] = ..., hide_authorizations: _Optional[bool] = ..., hide_receipts: _Optional[bool] = ..., hide_support: _Optional[bool] = ..., hide_scheduling: _Optional[bool] = ..., hide_fleet: _Optional[bool] = ..., hide_quotes: _Optional[bool] = ..., allow_service_order_request: _Optional[bool] = ..., hide_orders_history: _Optional[bool] = ..., hide_service_orders_history: _Optional[bool] = ..., hide_contracts_history: _Optional[bool] = ..., hide_carteirinha_history: _Optional[bool] = ..., hide_authorizations_history: _Optional[bool] = ..., hide_receipts_history: _Optional[bool] = ..., history_recent_count: _Optional[int] = ..., payout_after_attendance: _Optional[bool] = ..., carteirinha_name: _Optional[str] = ..., authorizations_name: _Optional[str] = ..., social_links: _Optional[_Union[PortalSocialLinks, _Mapping]] = ..., partnerships_name: _Optional[str] = ..., carteirinha_background_url: _Optional[str] = ..., hide_platform_brand: _Optional[bool] = ..., title_bar_background_color: _Optional[str] = ..., title_bar_text_color: _Optional[str] = ..., install_mode: _Optional[_Union[_config_pb2.PortalInstallMode, str]] = ..., allow_daily_report: _Optional[bool] = ..., daily_reports_enabled: _Optional[bool] = ..., google_analytics_id: _Optional[str] = ..., carteirinha_terms: _Optional[str] = ...) -> None: ...

class PortalSocialLinks(_message.Message):
    __slots__ = ("instagram", "facebook", "whatsapp", "youtube", "tiktok", "linkedin", "site")
    INSTAGRAM_FIELD_NUMBER: _ClassVar[int]
    FACEBOOK_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_FIELD_NUMBER: _ClassVar[int]
    YOUTUBE_FIELD_NUMBER: _ClassVar[int]
    TIKTOK_FIELD_NUMBER: _ClassVar[int]
    LINKEDIN_FIELD_NUMBER: _ClassVar[int]
    SITE_FIELD_NUMBER: _ClassVar[int]
    instagram: str
    facebook: str
    whatsapp: str
    youtube: str
    tiktok: str
    linkedin: str
    site: str
    def __init__(self, instagram: _Optional[str] = ..., facebook: _Optional[str] = ..., whatsapp: _Optional[str] = ..., youtube: _Optional[str] = ..., tiktok: _Optional[str] = ..., linkedin: _Optional[str] = ..., site: _Optional[str] = ...) -> None: ...

class PortalUserInfo(_message.Message):
    __slots__ = ("id", "name", "email", "phone", "cpf_cnpj", "avatar_link", "person_id", "org_id", "org_name", "profissional")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    AVATAR_LINK_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    ORG_NAME_FIELD_NUMBER: _ClassVar[int]
    PROFISSIONAL_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    email: str
    phone: str
    cpf_cnpj: str
    avatar_link: str
    person_id: str
    org_id: str
    org_name: str
    profissional: bool
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ..., cpf_cnpj: _Optional[str] = ..., avatar_link: _Optional[str] = ..., person_id: _Optional[str] = ..., org_id: _Optional[str] = ..., org_name: _Optional[str] = ..., profissional: _Optional[bool] = ...) -> None: ...

class GetProfileRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetProfileResponse(_message.Message):
    __slots__ = ("user", "address")
    USER_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    user: PortalUserInfo
    address: PortalAddress
    def __init__(self, user: _Optional[_Union[PortalUserInfo, _Mapping]] = ..., address: _Optional[_Union[PortalAddress, _Mapping]] = ...) -> None: ...

class UpdateProfileRequest(_message.Message):
    __slots__ = ("name", "phone", "address", "email")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    name: str
    phone: str
    address: PortalAddress
    email: str
    def __init__(self, name: _Optional[str] = ..., phone: _Optional[str] = ..., address: _Optional[_Union[PortalAddress, _Mapping]] = ..., email: _Optional[str] = ...) -> None: ...

class UpdateProfileResponse(_message.Message):
    __slots__ = ("user",)
    USER_FIELD_NUMBER: _ClassVar[int]
    user: PortalUserInfo
    def __init__(self, user: _Optional[_Union[PortalUserInfo, _Mapping]] = ...) -> None: ...

class PortalChangePasswordRequest(_message.Message):
    __slots__ = ("current_password", "new_password")
    CURRENT_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    NEW_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    current_password: str
    new_password: str
    def __init__(self, current_password: _Optional[str] = ..., new_password: _Optional[str] = ...) -> None: ...

class PortalChangePasswordResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class PortalAddress(_message.Message):
    __slots__ = ("cep", "logradouro", "numero", "complemento", "bairro", "cidade", "uf")
    CEP_FIELD_NUMBER: _ClassVar[int]
    LOGRADOURO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    COMPLEMENTO_FIELD_NUMBER: _ClassVar[int]
    BAIRRO_FIELD_NUMBER: _ClassVar[int]
    CIDADE_FIELD_NUMBER: _ClassVar[int]
    UF_FIELD_NUMBER: _ClassVar[int]
    cep: str
    logradouro: str
    numero: str
    complemento: str
    bairro: str
    cidade: str
    uf: str
    def __init__(self, cep: _Optional[str] = ..., logradouro: _Optional[str] = ..., numero: _Optional[str] = ..., complemento: _Optional[str] = ..., bairro: _Optional[str] = ..., cidade: _Optional[str] = ..., uf: _Optional[str] = ...) -> None: ...

class PortalOrder(_message.Message):
    __slots__ = ("id", "numero", "tipo", "situacao", "data", "valor_total", "items", "vendedor_nome", "previsao_entrega", "nfe_numero", "nfe_url_danfe", "checkout_url", "pessoa_nome", "payment_deadline", "appointment_start", "appointment_end", "professional_address")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    VALOR_TOTAL_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    VENDEDOR_NOME_FIELD_NUMBER: _ClassVar[int]
    PREVISAO_ENTREGA_FIELD_NUMBER: _ClassVar[int]
    NFE_NUMERO_FIELD_NUMBER: _ClassVar[int]
    NFE_URL_DANFE_FIELD_NUMBER: _ClassVar[int]
    CHECKOUT_URL_FIELD_NUMBER: _ClassVar[int]
    PESSOA_NOME_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_DEADLINE_FIELD_NUMBER: _ClassVar[int]
    APPOINTMENT_START_FIELD_NUMBER: _ClassVar[int]
    APPOINTMENT_END_FIELD_NUMBER: _ClassVar[int]
    PROFESSIONAL_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    id: str
    numero: int
    tipo: str
    situacao: str
    data: _timestamp_pb2.Timestamp
    valor_total: float
    items: _containers.RepeatedCompositeFieldContainer[PortalOrderItem]
    vendedor_nome: str
    previsao_entrega: _timestamp_pb2.Timestamp
    nfe_numero: int
    nfe_url_danfe: str
    checkout_url: str
    pessoa_nome: str
    payment_deadline: _timestamp_pb2.Timestamp
    appointment_start: _timestamp_pb2.Timestamp
    appointment_end: _timestamp_pb2.Timestamp
    professional_address: str
    def __init__(self, id: _Optional[str] = ..., numero: _Optional[int] = ..., tipo: _Optional[str] = ..., situacao: _Optional[str] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valor_total: _Optional[float] = ..., items: _Optional[_Iterable[_Union[PortalOrderItem, _Mapping]]] = ..., vendedor_nome: _Optional[str] = ..., previsao_entrega: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., nfe_numero: _Optional[int] = ..., nfe_url_danfe: _Optional[str] = ..., checkout_url: _Optional[str] = ..., pessoa_nome: _Optional[str] = ..., payment_deadline: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., appointment_start: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., appointment_end: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., professional_address: _Optional[str] = ...) -> None: ...

class GetPortalPartnershipsRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class ListMyPartnershipsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CreateMyContractRequest(_message.Message):
    __slots__ = ("service_id", "seller_id", "terms_accepted")
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    SELLER_ID_FIELD_NUMBER: _ClassVar[int]
    TERMS_ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    service_id: str
    seller_id: str
    terms_accepted: bool
    def __init__(self, service_id: _Optional[str] = ..., seller_id: _Optional[str] = ..., terms_accepted: _Optional[bool] = ...) -> None: ...

class ListPortalContractServicesRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class PortalContractServicesResponse(_message.Message):
    __slots__ = ("services",)
    SERVICES_FIELD_NUMBER: _ClassVar[int]
    services: _containers.RepeatedCompositeFieldContainer[PortalContractService]
    def __init__(self, services: _Optional[_Iterable[_Union[PortalContractService, _Mapping]]] = ...) -> None: ...

class ListMyContractServicesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PortalContractService(_message.Message):
    __slots__ = ("service_id", "name", "description", "price", "has_contract", "requires_terms")
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    HAS_CONTRACT_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_TERMS_FIELD_NUMBER: _ClassVar[int]
    service_id: str
    name: str
    description: str
    price: float
    has_contract: bool
    requires_terms: bool
    def __init__(self, service_id: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., price: _Optional[float] = ..., has_contract: _Optional[bool] = ..., requires_terms: _Optional[bool] = ...) -> None: ...

class PortalCustomer(_message.Message):
    __slots__ = ("name", "cpf_cnpj", "email", "phone")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    name: str
    cpf_cnpj: str
    email: str
    phone: str
    def __init__(self, name: _Optional[str] = ..., cpf_cnpj: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ...) -> None: ...

class CreatePublicAuthorizationRequest(_message.Message):
    __slots__ = ("org_id", "authorization", "customer", "captcha_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZATION_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_FIELD_NUMBER: _ClassVar[int]
    CAPTCHA_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    authorization: CreateMyAuthorizationRequest
    customer: PortalCustomer
    captcha_token: str
    def __init__(self, org_id: _Optional[str] = ..., authorization: _Optional[_Union[CreateMyAuthorizationRequest, _Mapping]] = ..., customer: _Optional[_Union[PortalCustomer, _Mapping]] = ..., captcha_token: _Optional[str] = ...) -> None: ...

class CreatePublicContractRequest(_message.Message):
    __slots__ = ("org_id", "contract", "customer", "captcha_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_FIELD_NUMBER: _ClassVar[int]
    CAPTCHA_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    contract: CreateMyContractRequest
    customer: PortalCustomer
    captcha_token: str
    def __init__(self, org_id: _Optional[str] = ..., contract: _Optional[_Union[CreateMyContractRequest, _Mapping]] = ..., customer: _Optional[_Union[PortalCustomer, _Mapping]] = ..., captcha_token: _Optional[str] = ...) -> None: ...

class ListPublicBookingSlotsRequest(_message.Message):
    __slots__ = ("org_id", "slots")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SLOTS_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    slots: ListBookingSlotsRequest
    def __init__(self, org_id: _Optional[str] = ..., slots: _Optional[_Union[ListBookingSlotsRequest, _Mapping]] = ...) -> None: ...

class CreateMyContractResponse(_message.Message):
    __slots__ = ("contract",)
    CONTRACT_FIELD_NUMBER: _ClassVar[int]
    contract: PortalContract
    def __init__(self, contract: _Optional[_Union[PortalContract, _Mapping]] = ...) -> None: ...

class PortalPartnershipsResponse(_message.Message):
    __slots__ = ("partnerships",)
    PARTNERSHIPS_FIELD_NUMBER: _ClassVar[int]
    partnerships: _containers.RepeatedCompositeFieldContainer[PortalPartnership]
    def __init__(self, partnerships: _Optional[_Iterable[_Union[PortalPartnership, _Mapping]]] = ...) -> None: ...

class PortalPartnership(_message.Message):
    __slots__ = ("partnership_id", "partnership_name", "professionals", "services", "benefits", "requires_contract", "contract_service_id", "contract_service_name", "contract_service_price", "contract_service_available", "has_valid_contract", "contract_requires_terms")
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    PARTNERSHIP_NAME_FIELD_NUMBER: _ClassVar[int]
    PROFESSIONALS_FIELD_NUMBER: _ClassVar[int]
    SERVICES_FIELD_NUMBER: _ClassVar[int]
    BENEFITS_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_CONTRACT_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_SERVICE_PRICE_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_SERVICE_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    HAS_VALID_CONTRACT_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_REQUIRES_TERMS_FIELD_NUMBER: _ClassVar[int]
    partnership_id: str
    partnership_name: str
    professionals: _containers.RepeatedCompositeFieldContainer[PortalPartnershipProfessional]
    services: _containers.RepeatedCompositeFieldContainer[PortalPartnershipService]
    benefits: str
    requires_contract: bool
    contract_service_id: str
    contract_service_name: str
    contract_service_price: float
    contract_service_available: bool
    has_valid_contract: bool
    contract_requires_terms: bool
    def __init__(self, partnership_id: _Optional[str] = ..., partnership_name: _Optional[str] = ..., professionals: _Optional[_Iterable[_Union[PortalPartnershipProfessional, _Mapping]]] = ..., services: _Optional[_Iterable[_Union[PortalPartnershipService, _Mapping]]] = ..., benefits: _Optional[str] = ..., requires_contract: _Optional[bool] = ..., contract_service_id: _Optional[str] = ..., contract_service_name: _Optional[str] = ..., contract_service_price: _Optional[float] = ..., contract_service_available: _Optional[bool] = ..., has_valid_contract: _Optional[bool] = ..., contract_requires_terms: _Optional[bool] = ...) -> None: ...

class PortalPartnershipProfessional(_message.Message):
    __slots__ = ("person_id", "name", "specialty", "registration_number", "photo_url", "resource_id", "payment_minutes", "requires_schedule", "service_ids", "specialties", "service_prices", "books_by_shift", "books_by_contact", "performed_service_ids", "description", "extra_photo_urls")
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SPECIALTY_FIELD_NUMBER: _ClassVar[int]
    REGISTRATION_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PHOTO_URL_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_MINUTES_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_IDS_FIELD_NUMBER: _ClassVar[int]
    SPECIALTIES_FIELD_NUMBER: _ClassVar[int]
    SERVICE_PRICES_FIELD_NUMBER: _ClassVar[int]
    BOOKS_BY_SHIFT_FIELD_NUMBER: _ClassVar[int]
    BOOKS_BY_CONTACT_FIELD_NUMBER: _ClassVar[int]
    PERFORMED_SERVICE_IDS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    EXTRA_PHOTO_URLS_FIELD_NUMBER: _ClassVar[int]
    person_id: str
    name: str
    specialty: str
    registration_number: str
    photo_url: str
    resource_id: str
    payment_minutes: int
    requires_schedule: bool
    service_ids: _containers.RepeatedScalarFieldContainer[str]
    specialties: _containers.RepeatedCompositeFieldContainer[PortalSpecialty]
    service_prices: _containers.RepeatedCompositeFieldContainer[PortalServicePrice]
    books_by_shift: bool
    books_by_contact: bool
    performed_service_ids: _containers.RepeatedScalarFieldContainer[str]
    description: str
    extra_photo_urls: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, person_id: _Optional[str] = ..., name: _Optional[str] = ..., specialty: _Optional[str] = ..., registration_number: _Optional[str] = ..., photo_url: _Optional[str] = ..., resource_id: _Optional[str] = ..., payment_minutes: _Optional[int] = ..., requires_schedule: _Optional[bool] = ..., service_ids: _Optional[_Iterable[str]] = ..., specialties: _Optional[_Iterable[_Union[PortalSpecialty, _Mapping]]] = ..., service_prices: _Optional[_Iterable[_Union[PortalServicePrice, _Mapping]]] = ..., books_by_shift: _Optional[bool] = ..., books_by_contact: _Optional[bool] = ..., performed_service_ids: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., extra_photo_urls: _Optional[_Iterable[str]] = ...) -> None: ...

class PortalServicePrice(_message.Message):
    __slots__ = ("service_id", "amount")
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    service_id: str
    amount: float
    def __init__(self, service_id: _Optional[str] = ..., amount: _Optional[float] = ...) -> None: ...

class PortalSpecialty(_message.Message):
    __slots__ = ("id", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class PortalPartnershipService(_message.Message):
    __slots__ = ("service_id", "name", "amount", "description", "categoria_nome", "especialidade_id", "especialidade_nome", "contract_exempt", "categoria_listing")
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CATEGORIA_NOME_FIELD_NUMBER: _ClassVar[int]
    ESPECIALIDADE_ID_FIELD_NUMBER: _ClassVar[int]
    ESPECIALIDADE_NOME_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_EXEMPT_FIELD_NUMBER: _ClassVar[int]
    CATEGORIA_LISTING_FIELD_NUMBER: _ClassVar[int]
    service_id: str
    name: str
    amount: float
    description: str
    categoria_nome: str
    especialidade_id: str
    especialidade_nome: str
    contract_exempt: bool
    categoria_listing: str
    def __init__(self, service_id: _Optional[str] = ..., name: _Optional[str] = ..., amount: _Optional[float] = ..., description: _Optional[str] = ..., categoria_nome: _Optional[str] = ..., especialidade_id: _Optional[str] = ..., especialidade_nome: _Optional[str] = ..., contract_exempt: _Optional[bool] = ..., categoria_listing: _Optional[str] = ...) -> None: ...

class CreateMyAuthorizationRequest(_message.Message):
    __slots__ = ("partnership_id", "professional_id", "service_ids", "resource_id", "start_time", "seller_id")
    PARTNERSHIP_ID_FIELD_NUMBER: _ClassVar[int]
    PROFESSIONAL_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_IDS_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    SELLER_ID_FIELD_NUMBER: _ClassVar[int]
    partnership_id: str
    professional_id: str
    service_ids: _containers.RepeatedScalarFieldContainer[str]
    resource_id: str
    start_time: _timestamp_pb2.Timestamp
    seller_id: str
    def __init__(self, partnership_id: _Optional[str] = ..., professional_id: _Optional[str] = ..., service_ids: _Optional[_Iterable[str]] = ..., resource_id: _Optional[str] = ..., start_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., seller_id: _Optional[str] = ...) -> None: ...

class CreateMyAuthorizationResponse(_message.Message):
    __slots__ = ("authorization", "contact_message_sent")
    AUTHORIZATION_FIELD_NUMBER: _ClassVar[int]
    CONTACT_MESSAGE_SENT_FIELD_NUMBER: _ClassVar[int]
    authorization: PortalOrder
    contact_message_sent: bool
    def __init__(self, authorization: _Optional[_Union[PortalOrder, _Mapping]] = ..., contact_message_sent: _Optional[bool] = ...) -> None: ...

class PortalOrderItem(_message.Message):
    __slots__ = ("id", "produto_nome", "quantidade", "valor_unitario", "valor_total", "unidade", "tipo")
    ID_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_NOME_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    VALOR_UNITARIO_FIELD_NUMBER: _ClassVar[int]
    VALOR_TOTAL_FIELD_NUMBER: _ClassVar[int]
    UNIDADE_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    id: str
    produto_nome: str
    quantidade: float
    valor_unitario: float
    valor_total: float
    unidade: str
    tipo: str
    def __init__(self, id: _Optional[str] = ..., produto_nome: _Optional[str] = ..., quantidade: _Optional[float] = ..., valor_unitario: _Optional[float] = ..., valor_total: _Optional[float] = ..., unidade: _Optional[str] = ..., tipo: _Optional[str] = ...) -> None: ...

class ListMyOrdersRequest(_message.Message):
    __slots__ = ("filter", "situacao", "tipo", "como_profissional")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    COMO_PROFISSIONAL_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    situacao: str
    tipo: str
    como_profissional: bool
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., situacao: _Optional[str] = ..., tipo: _Optional[str] = ..., como_profissional: _Optional[bool] = ...) -> None: ...

class ListMyOrdersResponse(_message.Message):
    __slots__ = ("orders", "has_more")
    ORDERS_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    orders: _containers.RepeatedCompositeFieldContainer[PortalOrder]
    has_more: bool
    def __init__(self, orders: _Optional[_Iterable[_Union[PortalOrder, _Mapping]]] = ..., has_more: _Optional[bool] = ...) -> None: ...

class GetMyOrderRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetMyOrderResponse(_message.Message):
    __slots__ = ("order",)
    ORDER_FIELD_NUMBER: _ClassVar[int]
    order: PortalOrder
    def __init__(self, order: _Optional[_Union[PortalOrder, _Mapping]] = ...) -> None: ...

class CancelMyOrderRequest(_message.Message):
    __slots__ = ("id", "motivo")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class CancelMyOrderResponse(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class PrintMyOrderRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class PrintMyOrderResponse(_message.Message):
    __slots__ = ("pdf_base64",)
    PDF_BASE64_FIELD_NUMBER: _ClassVar[int]
    pdf_base64: str
    def __init__(self, pdf_base64: _Optional[str] = ...) -> None: ...

class PortalServiceOrder(_message.Message):
    __slots__ = ("id", "numero", "situacao", "data", "valor_total", "descricao", "previsao_entrega", "data_entrega", "vendedor_nome", "items")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    VALOR_TOTAL_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    PREVISAO_ENTREGA_FIELD_NUMBER: _ClassVar[int]
    DATA_ENTREGA_FIELD_NUMBER: _ClassVar[int]
    VENDEDOR_NOME_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    id: str
    numero: int
    situacao: str
    data: _timestamp_pb2.Timestamp
    valor_total: float
    descricao: str
    previsao_entrega: _timestamp_pb2.Timestamp
    data_entrega: _timestamp_pb2.Timestamp
    vendedor_nome: str
    items: _containers.RepeatedCompositeFieldContainer[PortalOrderItem]
    def __init__(self, id: _Optional[str] = ..., numero: _Optional[int] = ..., situacao: _Optional[str] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valor_total: _Optional[float] = ..., descricao: _Optional[str] = ..., previsao_entrega: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_entrega: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., vendedor_nome: _Optional[str] = ..., items: _Optional[_Iterable[_Union[PortalOrderItem, _Mapping]]] = ...) -> None: ...

class ListMyServiceOrdersRequest(_message.Message):
    __slots__ = ("filter", "situacao")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    situacao: str
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., situacao: _Optional[str] = ...) -> None: ...

class ListMyServiceOrdersResponse(_message.Message):
    __slots__ = ("service_orders",)
    SERVICE_ORDERS_FIELD_NUMBER: _ClassVar[int]
    service_orders: _containers.RepeatedCompositeFieldContainer[PortalServiceOrder]
    def __init__(self, service_orders: _Optional[_Iterable[_Union[PortalServiceOrder, _Mapping]]] = ...) -> None: ...

class GetMyServiceOrderRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class CreateMyServiceOrderRequest(_message.Message):
    __slots__ = ("descricao", "identificacao", "modelo")
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    IDENTIFICACAO_FIELD_NUMBER: _ClassVar[int]
    MODELO_FIELD_NUMBER: _ClassVar[int]
    descricao: str
    identificacao: str
    modelo: str
    def __init__(self, descricao: _Optional[str] = ..., identificacao: _Optional[str] = ..., modelo: _Optional[str] = ...) -> None: ...

class CreateMyServiceOrderResponse(_message.Message):
    __slots__ = ("service_order",)
    SERVICE_ORDER_FIELD_NUMBER: _ClassVar[int]
    service_order: PortalServiceOrder
    def __init__(self, service_order: _Optional[_Union[PortalServiceOrder, _Mapping]] = ...) -> None: ...

class GetMyServiceOrderResponse(_message.Message):
    __slots__ = ("service_order",)
    SERVICE_ORDER_FIELD_NUMBER: _ClassVar[int]
    service_order: PortalServiceOrder
    def __init__(self, service_order: _Optional[_Union[PortalServiceOrder, _Mapping]] = ...) -> None: ...

class PrintMyServiceOrderRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class PrintMyServiceOrderResponse(_message.Message):
    __slots__ = ("pdf_base64",)
    PDF_BASE64_FIELD_NUMBER: _ClassVar[int]
    pdf_base64: str
    def __init__(self, pdf_base64: _Optional[str] = ...) -> None: ...

class PortalDailyReport(_message.Message):
    __slots__ = ("id", "service_order_id", "service_order_numero", "codigo", "numero", "status", "status_descricao", "situacao_servico", "situacao_servico_descricao", "data_execucao", "servico_realizado", "impedimentos", "equipe", "total_minutos", "horas50_minutos", "horas100_minutos", "noturno_minutos", "fotos", "finalizado_em", "assinado", "editavel", "created_at", "unidade", "setor_solicitante", "responsavel_local")
    ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ORDER_NUMERO_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    STATUS_DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_SERVICO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_SERVICO_DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    DATA_EXECUCAO_FIELD_NUMBER: _ClassVar[int]
    SERVICO_REALIZADO_FIELD_NUMBER: _ClassVar[int]
    IMPEDIMENTOS_FIELD_NUMBER: _ClassVar[int]
    EQUIPE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS50_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS100_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    NOTURNO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    FOTOS_FIELD_NUMBER: _ClassVar[int]
    FINALIZADO_EM_FIELD_NUMBER: _ClassVar[int]
    ASSINADO_FIELD_NUMBER: _ClassVar[int]
    EDITAVEL_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UNIDADE_FIELD_NUMBER: _ClassVar[int]
    SETOR_SOLICITANTE_FIELD_NUMBER: _ClassVar[int]
    RESPONSAVEL_LOCAL_FIELD_NUMBER: _ClassVar[int]
    id: str
    service_order_id: str
    service_order_numero: int
    codigo: str
    numero: int
    status: str
    status_descricao: str
    situacao_servico: str
    situacao_servico_descricao: str
    data_execucao: _timestamp_pb2.Timestamp
    servico_realizado: str
    impedimentos: str
    equipe: _containers.RepeatedCompositeFieldContainer[PortalDailyReportMember]
    total_minutos: int
    horas50_minutos: int
    horas100_minutos: int
    noturno_minutos: int
    fotos: _containers.RepeatedCompositeFieldContainer[PortalDailyReportPhoto]
    finalizado_em: _timestamp_pb2.Timestamp
    assinado: bool
    editavel: bool
    created_at: _timestamp_pb2.Timestamp
    unidade: str
    setor_solicitante: str
    responsavel_local: str
    def __init__(self, id: _Optional[str] = ..., service_order_id: _Optional[str] = ..., service_order_numero: _Optional[int] = ..., codigo: _Optional[str] = ..., numero: _Optional[int] = ..., status: _Optional[str] = ..., status_descricao: _Optional[str] = ..., situacao_servico: _Optional[str] = ..., situacao_servico_descricao: _Optional[str] = ..., data_execucao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., servico_realizado: _Optional[str] = ..., impedimentos: _Optional[str] = ..., equipe: _Optional[_Iterable[_Union[PortalDailyReportMember, _Mapping]]] = ..., total_minutos: _Optional[int] = ..., horas50_minutos: _Optional[int] = ..., horas100_minutos: _Optional[int] = ..., noturno_minutos: _Optional[int] = ..., fotos: _Optional[_Iterable[_Union[PortalDailyReportPhoto, _Mapping]]] = ..., finalizado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., assinado: _Optional[bool] = ..., editavel: _Optional[bool] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., unidade: _Optional[str] = ..., setor_solicitante: _Optional[str] = ..., responsavel_local: _Optional[str] = ...) -> None: ...

class PortalDailyReportMember(_message.Message):
    __slots__ = ("id", "nome", "funcao", "entrada", "saida", "intervalo_minutos", "total_minutos", "horas50_minutos", "horas100_minutos", "noturno_minutos", "observacao")
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    FUNCAO_FIELD_NUMBER: _ClassVar[int]
    ENTRADA_FIELD_NUMBER: _ClassVar[int]
    SAIDA_FIELD_NUMBER: _ClassVar[int]
    INTERVALO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS50_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    HORAS100_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    NOTURNO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    id: str
    nome: str
    funcao: str
    entrada: _timestamp_pb2.Timestamp
    saida: _timestamp_pb2.Timestamp
    intervalo_minutos: int
    total_minutos: int
    horas50_minutos: int
    horas100_minutos: int
    noturno_minutos: int
    observacao: str
    def __init__(self, id: _Optional[str] = ..., nome: _Optional[str] = ..., funcao: _Optional[str] = ..., entrada: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., saida: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., intervalo_minutos: _Optional[int] = ..., total_minutos: _Optional[int] = ..., horas50_minutos: _Optional[int] = ..., horas100_minutos: _Optional[int] = ..., noturno_minutos: _Optional[int] = ..., observacao: _Optional[str] = ...) -> None: ...

class PortalDailyReportPhoto(_message.Message):
    __slots__ = ("id", "nome", "link")
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    id: str
    nome: str
    link: str
    def __init__(self, id: _Optional[str] = ..., nome: _Optional[str] = ..., link: _Optional[str] = ...) -> None: ...

class PortalDailyReportInput(_message.Message):
    __slots__ = ("data_execucao", "situacao_servico", "servico_realizado", "impedimentos", "equipe")
    DATA_EXECUCAO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_SERVICO_FIELD_NUMBER: _ClassVar[int]
    SERVICO_REALIZADO_FIELD_NUMBER: _ClassVar[int]
    IMPEDIMENTOS_FIELD_NUMBER: _ClassVar[int]
    EQUIPE_FIELD_NUMBER: _ClassVar[int]
    data_execucao: _timestamp_pb2.Timestamp
    situacao_servico: str
    servico_realizado: str
    impedimentos: str
    equipe: _containers.RepeatedCompositeFieldContainer[PortalDailyReportMember]
    def __init__(self, data_execucao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., situacao_servico: _Optional[str] = ..., servico_realizado: _Optional[str] = ..., impedimentos: _Optional[str] = ..., equipe: _Optional[_Iterable[_Union[PortalDailyReportMember, _Mapping]]] = ...) -> None: ...

class ListMyDailyReportsRequest(_message.Message):
    __slots__ = ("service_order_id", "filter")
    SERVICE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    service_order_id: str
    filter: _filter_pb2.Filter
    def __init__(self, service_order_id: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListMyDailyReportsResponse(_message.Message):
    __slots__ = ("daily_reports", "has_more")
    DAILY_REPORTS_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    daily_reports: _containers.RepeatedCompositeFieldContainer[PortalDailyReport]
    has_more: bool
    def __init__(self, daily_reports: _Optional[_Iterable[_Union[PortalDailyReport, _Mapping]]] = ..., has_more: _Optional[bool] = ...) -> None: ...

class GetMyDailyReportRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetMyDailyReportResponse(_message.Message):
    __slots__ = ("daily_report",)
    DAILY_REPORT_FIELD_NUMBER: _ClassVar[int]
    daily_report: PortalDailyReport
    def __init__(self, daily_report: _Optional[_Union[PortalDailyReport, _Mapping]] = ...) -> None: ...

class CreateMyDailyReportRequest(_message.Message):
    __slots__ = ("service_order_id", "daily_report")
    SERVICE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    DAILY_REPORT_FIELD_NUMBER: _ClassVar[int]
    service_order_id: str
    daily_report: PortalDailyReportInput
    def __init__(self, service_order_id: _Optional[str] = ..., daily_report: _Optional[_Union[PortalDailyReportInput, _Mapping]] = ...) -> None: ...

class CreateMyDailyReportResponse(_message.Message):
    __slots__ = ("daily_report",)
    DAILY_REPORT_FIELD_NUMBER: _ClassVar[int]
    daily_report: PortalDailyReport
    def __init__(self, daily_report: _Optional[_Union[PortalDailyReport, _Mapping]] = ...) -> None: ...

class UpdateMyDailyReportRequest(_message.Message):
    __slots__ = ("id", "daily_report", "service_order_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    DAILY_REPORT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    daily_report: PortalDailyReportInput
    service_order_id: str
    def __init__(self, id: _Optional[str] = ..., daily_report: _Optional[_Union[PortalDailyReportInput, _Mapping]] = ..., service_order_id: _Optional[str] = ...) -> None: ...

class UpdateMyDailyReportResponse(_message.Message):
    __slots__ = ("daily_report",)
    DAILY_REPORT_FIELD_NUMBER: _ClassVar[int]
    daily_report: PortalDailyReport
    def __init__(self, daily_report: _Optional[_Union[PortalDailyReport, _Mapping]] = ...) -> None: ...

class FinalizeMyDailyReportRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class FinalizeMyDailyReportResponse(_message.Message):
    __slots__ = ("daily_report",)
    DAILY_REPORT_FIELD_NUMBER: _ClassVar[int]
    daily_report: PortalDailyReport
    def __init__(self, daily_report: _Optional[_Union[PortalDailyReport, _Mapping]] = ...) -> None: ...

class PrintMyDailyReportRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class PrintMyDailyReportResponse(_message.Message):
    __slots__ = ("pdf_base64",)
    PDF_BASE64_FIELD_NUMBER: _ClassVar[int]
    pdf_base64: str
    def __init__(self, pdf_base64: _Optional[str] = ...) -> None: ...

class UploadMyDailyReportPhotoRequest(_message.Message):
    __slots__ = ("id", "base64_content", "file_name")
    ID_FIELD_NUMBER: _ClassVar[int]
    BASE64_CONTENT_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    base64_content: str
    file_name: str
    def __init__(self, id: _Optional[str] = ..., base64_content: _Optional[str] = ..., file_name: _Optional[str] = ...) -> None: ...

class UploadMyDailyReportPhotoResponse(_message.Message):
    __slots__ = ("daily_report",)
    DAILY_REPORT_FIELD_NUMBER: _ClassVar[int]
    daily_report: PortalDailyReport
    def __init__(self, daily_report: _Optional[_Union[PortalDailyReport, _Mapping]] = ...) -> None: ...

class PortalContract(_message.Message):
    __slots__ = ("id", "numero", "situacao", "data_inicio", "data_fim", "valor_total", "descricao", "recorrencia", "numero_contrato", "validade", "prazo_pagamento", "carteirinha", "checkout_url", "renovacao_id", "foto_url", "foto_status", "foto_observacao", "titular", "pode_renovar", "renovacao_disponivel_em")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    DATA_INICIO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIM_FIELD_NUMBER: _ClassVar[int]
    VALOR_TOTAL_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    RECORRENCIA_FIELD_NUMBER: _ClassVar[int]
    NUMERO_CONTRATO_FIELD_NUMBER: _ClassVar[int]
    VALIDADE_FIELD_NUMBER: _ClassVar[int]
    PRAZO_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    CARTEIRINHA_FIELD_NUMBER: _ClassVar[int]
    CHECKOUT_URL_FIELD_NUMBER: _ClassVar[int]
    RENOVACAO_ID_FIELD_NUMBER: _ClassVar[int]
    FOTO_URL_FIELD_NUMBER: _ClassVar[int]
    FOTO_STATUS_FIELD_NUMBER: _ClassVar[int]
    FOTO_OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    TITULAR_FIELD_NUMBER: _ClassVar[int]
    PODE_RENOVAR_FIELD_NUMBER: _ClassVar[int]
    RENOVACAO_DISPONIVEL_EM_FIELD_NUMBER: _ClassVar[int]
    id: str
    numero: int
    situacao: str
    data_inicio: _timestamp_pb2.Timestamp
    data_fim: _timestamp_pb2.Timestamp
    valor_total: float
    descricao: str
    recorrencia: str
    numero_contrato: str
    validade: _timestamp_pb2.Timestamp
    prazo_pagamento: _timestamp_pb2.Timestamp
    carteirinha: bool
    checkout_url: str
    renovacao_id: str
    foto_url: str
    foto_status: _filemanager_pb2.FileApprovalStatus
    foto_observacao: str
    titular: str
    pode_renovar: bool
    renovacao_disponivel_em: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., numero: _Optional[int] = ..., situacao: _Optional[str] = ..., data_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valor_total: _Optional[float] = ..., descricao: _Optional[str] = ..., recorrencia: _Optional[str] = ..., numero_contrato: _Optional[str] = ..., validade: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., prazo_pagamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., carteirinha: _Optional[bool] = ..., checkout_url: _Optional[str] = ..., renovacao_id: _Optional[str] = ..., foto_url: _Optional[str] = ..., foto_status: _Optional[_Union[_filemanager_pb2.FileApprovalStatus, str]] = ..., foto_observacao: _Optional[str] = ..., titular: _Optional[str] = ..., pode_renovar: _Optional[bool] = ..., renovacao_disponivel_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListMyContractsRequest(_message.Message):
    __slots__ = ("filter", "situacao")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    situacao: str
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., situacao: _Optional[str] = ...) -> None: ...

class ListMyContractsResponse(_message.Message):
    __slots__ = ("contracts",)
    CONTRACTS_FIELD_NUMBER: _ClassVar[int]
    contracts: _containers.RepeatedCompositeFieldContainer[PortalContract]
    def __init__(self, contracts: _Optional[_Iterable[_Union[PortalContract, _Mapping]]] = ...) -> None: ...

class GetMyContractRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetMyContractResponse(_message.Message):
    __slots__ = ("contract",)
    CONTRACT_FIELD_NUMBER: _ClassVar[int]
    contract: PortalContract
    def __init__(self, contract: _Optional[_Union[PortalContract, _Mapping]] = ...) -> None: ...

class RenewMyContractRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class RenewMyContractResponse(_message.Message):
    __slots__ = ("contract",)
    CONTRACT_FIELD_NUMBER: _ClassVar[int]
    contract: PortalContract
    def __init__(self, contract: _Optional[_Union[PortalContract, _Mapping]] = ...) -> None: ...

class UploadMyContractPhotoRequest(_message.Message):
    __slots__ = ("id", "base64_content", "file_name")
    ID_FIELD_NUMBER: _ClassVar[int]
    BASE64_CONTENT_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    base64_content: str
    file_name: str
    def __init__(self, id: _Optional[str] = ..., base64_content: _Optional[str] = ..., file_name: _Optional[str] = ...) -> None: ...

class UploadMyContractPhotoResponse(_message.Message):
    __slots__ = ("contract",)
    CONTRACT_FIELD_NUMBER: _ClassVar[int]
    contract: PortalContract
    def __init__(self, contract: _Optional[_Union[PortalContract, _Mapping]] = ...) -> None: ...

class PortalReceivable(_message.Message):
    __slots__ = ("id", "numero", "descricao", "valor", "valor_pago", "saldo", "vencimento", "data_pagamento", "situacao", "pedido_id", "pedido_numero", "boleto_url", "checkout_url")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    VALOR_PAGO_FIELD_NUMBER: _ClassVar[int]
    SALDO_FIELD_NUMBER: _ClassVar[int]
    VENCIMENTO_FIELD_NUMBER: _ClassVar[int]
    DATA_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    BOLETO_URL_FIELD_NUMBER: _ClassVar[int]
    CHECKOUT_URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    numero: int
    descricao: str
    valor: float
    valor_pago: float
    saldo: float
    vencimento: _timestamp_pb2.Timestamp
    data_pagamento: _timestamp_pb2.Timestamp
    situacao: str
    pedido_id: str
    pedido_numero: int
    boleto_url: str
    checkout_url: str
    def __init__(self, id: _Optional[str] = ..., numero: _Optional[int] = ..., descricao: _Optional[str] = ..., valor: _Optional[float] = ..., valor_pago: _Optional[float] = ..., saldo: _Optional[float] = ..., vencimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_pagamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., situacao: _Optional[str] = ..., pedido_id: _Optional[str] = ..., pedido_numero: _Optional[int] = ..., boleto_url: _Optional[str] = ..., checkout_url: _Optional[str] = ...) -> None: ...

class PortalReceipt(_message.Message):
    __slots__ = ("id", "descricao", "valor", "valor_recebido", "saldo", "vencimento", "data_recebimento", "situacao", "origem", "origem_id", "payment_requested_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    VALOR_RECEBIDO_FIELD_NUMBER: _ClassVar[int]
    SALDO_FIELD_NUMBER: _ClassVar[int]
    VENCIMENTO_FIELD_NUMBER: _ClassVar[int]
    DATA_RECEBIMENTO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_ID_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_REQUESTED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    descricao: str
    valor: float
    valor_recebido: float
    saldo: float
    vencimento: _timestamp_pb2.Timestamp
    data_recebimento: _timestamp_pb2.Timestamp
    situacao: str
    origem: str
    origem_id: str
    payment_requested_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., descricao: _Optional[str] = ..., valor: _Optional[float] = ..., valor_recebido: _Optional[float] = ..., saldo: _Optional[float] = ..., vencimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_recebimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., situacao: _Optional[str] = ..., origem: _Optional[str] = ..., origem_id: _Optional[str] = ..., payment_requested_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ConfirmMyAttendanceRequest(_message.Message):
    __slots__ = ("numero", "id")
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    numero: int
    id: str
    def __init__(self, numero: _Optional[int] = ..., id: _Optional[str] = ...) -> None: ...

class PortalAttendance(_message.Message):
    __slots__ = ("id", "numero", "confirmed_at", "confirmed_by", "customer_name", "services", "payout")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    CONFIRMED_AT_FIELD_NUMBER: _ClassVar[int]
    CONFIRMED_BY_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    SERVICES_FIELD_NUMBER: _ClassVar[int]
    PAYOUT_FIELD_NUMBER: _ClassVar[int]
    id: str
    numero: int
    confirmed_at: _timestamp_pb2.Timestamp
    confirmed_by: str
    customer_name: str
    services: str
    payout: float
    def __init__(self, id: _Optional[str] = ..., numero: _Optional[int] = ..., confirmed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., confirmed_by: _Optional[str] = ..., customer_name: _Optional[str] = ..., services: _Optional[str] = ..., payout: _Optional[float] = ...) -> None: ...

class ConfirmMyAttendanceResponse(_message.Message):
    __slots__ = ("attendance", "already_confirmed")
    ATTENDANCE_FIELD_NUMBER: _ClassVar[int]
    ALREADY_CONFIRMED_FIELD_NUMBER: _ClassVar[int]
    attendance: PortalAttendance
    already_confirmed: bool
    def __init__(self, attendance: _Optional[_Union[PortalAttendance, _Mapping]] = ..., already_confirmed: _Optional[bool] = ...) -> None: ...

class ListMyAttendancesRequest(_message.Message):
    __slots__ = ("filter",)
    FILTER_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListMyAttendancesResponse(_message.Message):
    __slots__ = ("attendances", "has_more")
    ATTENDANCES_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    attendances: _containers.RepeatedCompositeFieldContainer[PortalAttendance]
    has_more: bool
    def __init__(self, attendances: _Optional[_Iterable[_Union[PortalAttendance, _Mapping]]] = ..., has_more: _Optional[bool] = ...) -> None: ...

class RequestMyReceiptsRequest(_message.Message):
    __slots__ = ("ids",)
    IDS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, ids: _Optional[_Iterable[str]] = ...) -> None: ...

class RequestMyReceiptsResponse(_message.Message):
    __slots__ = ("requested",)
    REQUESTED_FIELD_NUMBER: _ClassVar[int]
    requested: int
    def __init__(self, requested: _Optional[int] = ...) -> None: ...

class ConfirmMyOrderReceiptRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ConfirmMyOrderReceiptResponse(_message.Message):
    __slots__ = ("numero", "tipo", "data_confirmacao", "confirmado_por", "ja_confirmado")
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    DATA_CONFIRMACAO_FIELD_NUMBER: _ClassVar[int]
    CONFIRMADO_POR_FIELD_NUMBER: _ClassVar[int]
    JA_CONFIRMADO_FIELD_NUMBER: _ClassVar[int]
    numero: int
    tipo: str
    data_confirmacao: _timestamp_pb2.Timestamp
    confirmado_por: str
    ja_confirmado: bool
    def __init__(self, numero: _Optional[int] = ..., tipo: _Optional[str] = ..., data_confirmacao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., confirmado_por: _Optional[str] = ..., ja_confirmado: _Optional[bool] = ...) -> None: ...

class ListMyReceiptsRequest(_message.Message):
    __slots__ = ("filter", "situacao")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    situacao: str
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., situacao: _Optional[str] = ...) -> None: ...

class ListMyReceiptsResponse(_message.Message):
    __slots__ = ("receipts", "total_a_receber", "total_vencido", "total_recebido", "has_more")
    RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_A_RECEBER_FIELD_NUMBER: _ClassVar[int]
    TOTAL_VENCIDO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_RECEBIDO_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    receipts: _containers.RepeatedCompositeFieldContainer[PortalReceipt]
    total_a_receber: float
    total_vencido: float
    total_recebido: float
    has_more: bool
    def __init__(self, receipts: _Optional[_Iterable[_Union[PortalReceipt, _Mapping]]] = ..., total_a_receber: _Optional[float] = ..., total_vencido: _Optional[float] = ..., total_recebido: _Optional[float] = ..., has_more: _Optional[bool] = ...) -> None: ...

class ListMyReceivablesRequest(_message.Message):
    __slots__ = ("filter", "situacao")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    situacao: str
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., situacao: _Optional[str] = ...) -> None: ...

class ListMyReceivablesResponse(_message.Message):
    __slots__ = ("receivables", "total_aberto", "total_vencido", "total_pago")
    RECEIVABLES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ABERTO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_VENCIDO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PAGO_FIELD_NUMBER: _ClassVar[int]
    receivables: _containers.RepeatedCompositeFieldContainer[PortalReceivable]
    total_aberto: float
    total_vencido: float
    total_pago: float
    def __init__(self, receivables: _Optional[_Iterable[_Union[PortalReceivable, _Mapping]]] = ..., total_aberto: _Optional[float] = ..., total_vencido: _Optional[float] = ..., total_pago: _Optional[float] = ...) -> None: ...

class GetDashboardRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetDashboardResponse(_message.Message):
    __slots__ = ("total_pedidos", "total_pedidos_abertos", "total_os", "total_os_abertas", "total_contratos", "total_contratos_ativos", "total_financeiro_aberto", "total_financeiro_vencido", "pedidos_recentes", "contas_vencidas")
    TOTAL_PEDIDOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PEDIDOS_ABERTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_OS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_OS_ABERTAS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_CONTRATOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_CONTRATOS_ATIVOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FINANCEIRO_ABERTO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FINANCEIRO_VENCIDO_FIELD_NUMBER: _ClassVar[int]
    PEDIDOS_RECENTES_FIELD_NUMBER: _ClassVar[int]
    CONTAS_VENCIDAS_FIELD_NUMBER: _ClassVar[int]
    total_pedidos: int
    total_pedidos_abertos: int
    total_os: int
    total_os_abertas: int
    total_contratos: int
    total_contratos_ativos: int
    total_financeiro_aberto: float
    total_financeiro_vencido: float
    pedidos_recentes: _containers.RepeatedCompositeFieldContainer[PortalOrder]
    contas_vencidas: _containers.RepeatedCompositeFieldContainer[PortalReceivable]
    def __init__(self, total_pedidos: _Optional[int] = ..., total_pedidos_abertos: _Optional[int] = ..., total_os: _Optional[int] = ..., total_os_abertas: _Optional[int] = ..., total_contratos: _Optional[int] = ..., total_contratos_ativos: _Optional[int] = ..., total_financeiro_aberto: _Optional[float] = ..., total_financeiro_vencido: _Optional[float] = ..., pedidos_recentes: _Optional[_Iterable[_Union[PortalOrder, _Mapping]]] = ..., contas_vencidas: _Optional[_Iterable[_Union[PortalReceivable, _Mapping]]] = ...) -> None: ...

class UpdatePortalAddressRequest(_message.Message):
    __slots__ = ("slug",)
    SLUG_FIELD_NUMBER: _ClassVar[int]
    slug: str
    def __init__(self, slug: _Optional[str] = ...) -> None: ...

class UpdatePortalAddressResponse(_message.Message):
    __slots__ = ("slug",)
    SLUG_FIELD_NUMBER: _ClassVar[int]
    slug: str
    def __init__(self, slug: _Optional[str] = ...) -> None: ...

class ShortenPortalLinkRequest(_message.Message):
    __slots__ = ("link",)
    LINK_FIELD_NUMBER: _ClassVar[int]
    link: str
    def __init__(self, link: _Optional[str] = ...) -> None: ...

class ShortenPortalLinkResponse(_message.Message):
    __slots__ = ("short_link",)
    SHORT_LINK_FIELD_NUMBER: _ClassVar[int]
    short_link: str
    def __init__(self, short_link: _Optional[str] = ...) -> None: ...

class GetMySectionsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMySectionsResponse(_message.Message):
    __slots__ = ("has_orders", "has_service_orders", "has_contracts", "has_carteirinha", "has_finance", "has_authorizations", "has_receipts", "has_support", "chat_javascript_code", "has_scheduling", "has_partnerships", "has_agenda", "has_fleet", "is_seller", "has_daily_reports", "has_quotes", "has_rh")
    HAS_ORDERS_FIELD_NUMBER: _ClassVar[int]
    HAS_SERVICE_ORDERS_FIELD_NUMBER: _ClassVar[int]
    HAS_CONTRACTS_FIELD_NUMBER: _ClassVar[int]
    HAS_CARTEIRINHA_FIELD_NUMBER: _ClassVar[int]
    HAS_FINANCE_FIELD_NUMBER: _ClassVar[int]
    HAS_AUTHORIZATIONS_FIELD_NUMBER: _ClassVar[int]
    HAS_RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    HAS_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    CHAT_JAVASCRIPT_CODE_FIELD_NUMBER: _ClassVar[int]
    HAS_SCHEDULING_FIELD_NUMBER: _ClassVar[int]
    HAS_PARTNERSHIPS_FIELD_NUMBER: _ClassVar[int]
    HAS_AGENDA_FIELD_NUMBER: _ClassVar[int]
    HAS_FLEET_FIELD_NUMBER: _ClassVar[int]
    IS_SELLER_FIELD_NUMBER: _ClassVar[int]
    HAS_DAILY_REPORTS_FIELD_NUMBER: _ClassVar[int]
    HAS_QUOTES_FIELD_NUMBER: _ClassVar[int]
    HAS_RH_FIELD_NUMBER: _ClassVar[int]
    has_orders: bool
    has_service_orders: bool
    has_contracts: bool
    has_carteirinha: bool
    has_finance: bool
    has_authorizations: bool
    has_receipts: bool
    has_support: bool
    chat_javascript_code: str
    has_scheduling: bool
    has_partnerships: bool
    has_agenda: bool
    has_fleet: bool
    is_seller: bool
    has_daily_reports: bool
    has_quotes: bool
    has_rh: bool
    def __init__(self, has_orders: _Optional[bool] = ..., has_service_orders: _Optional[bool] = ..., has_contracts: _Optional[bool] = ..., has_carteirinha: _Optional[bool] = ..., has_finance: _Optional[bool] = ..., has_authorizations: _Optional[bool] = ..., has_receipts: _Optional[bool] = ..., has_support: _Optional[bool] = ..., chat_javascript_code: _Optional[str] = ..., has_scheduling: _Optional[bool] = ..., has_partnerships: _Optional[bool] = ..., has_agenda: _Optional[bool] = ..., has_fleet: _Optional[bool] = ..., is_seller: _Optional[bool] = ..., has_daily_reports: _Optional[bool] = ..., has_quotes: _Optional[bool] = ..., has_rh: _Optional[bool] = ...) -> None: ...

class PortalVehicleDriver(_message.Message):
    __slots__ = ("nome", "cpf")
    NOME_FIELD_NUMBER: _ClassVar[int]
    CPF_FIELD_NUMBER: _ClassVar[int]
    nome: str
    cpf: str
    def __init__(self, nome: _Optional[str] = ..., cpf: _Optional[str] = ...) -> None: ...

class PortalVehicle(_message.Message):
    __slots__ = ("id", "placa", "modelo", "combustiveis", "limite_litros_abastecimento", "limite_valor_abastecimento", "limite_litros_dia", "limite_litros_mes", "motoristas", "ultimo_km", "ativo")
    ID_FIELD_NUMBER: _ClassVar[int]
    PLACA_FIELD_NUMBER: _ClassVar[int]
    MODELO_FIELD_NUMBER: _ClassVar[int]
    COMBUSTIVEIS_FIELD_NUMBER: _ClassVar[int]
    LIMITE_LITROS_ABASTECIMENTO_FIELD_NUMBER: _ClassVar[int]
    LIMITE_VALOR_ABASTECIMENTO_FIELD_NUMBER: _ClassVar[int]
    LIMITE_LITROS_DIA_FIELD_NUMBER: _ClassVar[int]
    LIMITE_LITROS_MES_FIELD_NUMBER: _ClassVar[int]
    MOTORISTAS_FIELD_NUMBER: _ClassVar[int]
    ULTIMO_KM_FIELD_NUMBER: _ClassVar[int]
    ATIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    placa: str
    modelo: str
    combustiveis: _containers.RepeatedScalarFieldContainer[str]
    limite_litros_abastecimento: float
    limite_valor_abastecimento: float
    limite_litros_dia: float
    limite_litros_mes: float
    motoristas: _containers.RepeatedCompositeFieldContainer[PortalVehicleDriver]
    ultimo_km: float
    ativo: bool
    def __init__(self, id: _Optional[str] = ..., placa: _Optional[str] = ..., modelo: _Optional[str] = ..., combustiveis: _Optional[_Iterable[str]] = ..., limite_litros_abastecimento: _Optional[float] = ..., limite_valor_abastecimento: _Optional[float] = ..., limite_litros_dia: _Optional[float] = ..., limite_litros_mes: _Optional[float] = ..., motoristas: _Optional[_Iterable[_Union[PortalVehicleDriver, _Mapping]]] = ..., ultimo_km: _Optional[float] = ..., ativo: _Optional[bool] = ...) -> None: ...

class ListMyVehiclesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListMyVehiclesResponse(_message.Message):
    __slots__ = ("vehicles",)
    VEHICLES_FIELD_NUMBER: _ClassVar[int]
    vehicles: _containers.RepeatedCompositeFieldContainer[PortalVehicle]
    def __init__(self, vehicles: _Optional[_Iterable[_Union[PortalVehicle, _Mapping]]] = ...) -> None: ...

class UpdateMyVehicleRequest(_message.Message):
    __slots__ = ("id", "limite_litros_abastecimento", "limite_valor_abastecimento", "limite_litros_dia", "limite_litros_mes", "motoristas")
    ID_FIELD_NUMBER: _ClassVar[int]
    LIMITE_LITROS_ABASTECIMENTO_FIELD_NUMBER: _ClassVar[int]
    LIMITE_VALOR_ABASTECIMENTO_FIELD_NUMBER: _ClassVar[int]
    LIMITE_LITROS_DIA_FIELD_NUMBER: _ClassVar[int]
    LIMITE_LITROS_MES_FIELD_NUMBER: _ClassVar[int]
    MOTORISTAS_FIELD_NUMBER: _ClassVar[int]
    id: str
    limite_litros_abastecimento: float
    limite_valor_abastecimento: float
    limite_litros_dia: float
    limite_litros_mes: float
    motoristas: _containers.RepeatedCompositeFieldContainer[PortalVehicleDriver]
    def __init__(self, id: _Optional[str] = ..., limite_litros_abastecimento: _Optional[float] = ..., limite_valor_abastecimento: _Optional[float] = ..., limite_litros_dia: _Optional[float] = ..., limite_litros_mes: _Optional[float] = ..., motoristas: _Optional[_Iterable[_Union[PortalVehicleDriver, _Mapping]]] = ...) -> None: ...

class UpdateMyVehicleResponse(_message.Message):
    __slots__ = ("vehicle",)
    VEHICLE_FIELD_NUMBER: _ClassVar[int]
    vehicle: PortalVehicle
    def __init__(self, vehicle: _Optional[_Union[PortalVehicle, _Mapping]] = ...) -> None: ...

class PortalFueling(_message.Message):
    __slots__ = ("pedido_id", "numero", "data", "veiculo_id", "placa", "km", "motorista", "combustiveis", "litros", "valor", "km_rodados", "km_por_litro")
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    VEICULO_ID_FIELD_NUMBER: _ClassVar[int]
    PLACA_FIELD_NUMBER: _ClassVar[int]
    KM_FIELD_NUMBER: _ClassVar[int]
    MOTORISTA_FIELD_NUMBER: _ClassVar[int]
    COMBUSTIVEIS_FIELD_NUMBER: _ClassVar[int]
    LITROS_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    KM_RODADOS_FIELD_NUMBER: _ClassVar[int]
    KM_POR_LITRO_FIELD_NUMBER: _ClassVar[int]
    pedido_id: str
    numero: int
    data: _timestamp_pb2.Timestamp
    veiculo_id: str
    placa: str
    km: float
    motorista: str
    combustiveis: _containers.RepeatedScalarFieldContainer[str]
    litros: float
    valor: float
    km_rodados: float
    km_por_litro: float
    def __init__(self, pedido_id: _Optional[str] = ..., numero: _Optional[int] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., veiculo_id: _Optional[str] = ..., placa: _Optional[str] = ..., km: _Optional[float] = ..., motorista: _Optional[str] = ..., combustiveis: _Optional[_Iterable[str]] = ..., litros: _Optional[float] = ..., valor: _Optional[float] = ..., km_rodados: _Optional[float] = ..., km_por_litro: _Optional[float] = ...) -> None: ...

class ListMyFuelingsRequest(_message.Message):
    __slots__ = ("veiculo_id", "data_inicial", "data_final")
    VEICULO_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_INICIAL_FIELD_NUMBER: _ClassVar[int]
    DATA_FINAL_FIELD_NUMBER: _ClassVar[int]
    veiculo_id: str
    data_inicial: _timestamp_pb2.Timestamp
    data_final: _timestamp_pb2.Timestamp
    def __init__(self, veiculo_id: _Optional[str] = ..., data_inicial: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_final: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListMyFuelingsResponse(_message.Message):
    __slots__ = ("fuelings", "total_litros", "total_valor")
    FUELINGS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_LITROS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_VALOR_FIELD_NUMBER: _ClassVar[int]
    fuelings: _containers.RepeatedCompositeFieldContainer[PortalFueling]
    total_litros: float
    total_valor: float
    def __init__(self, fuelings: _Optional[_Iterable[_Union[PortalFueling, _Mapping]]] = ..., total_litros: _Optional[float] = ..., total_valor: _Optional[float] = ...) -> None: ...

class PortalSupportCase(_message.Message):
    __slots__ = ("id", "number", "title", "status", "last_message_preview", "last_message_at", "created_at", "closed")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    CLOSED_FIELD_NUMBER: _ClassVar[int]
    id: str
    number: int
    title: str
    status: str
    last_message_preview: str
    last_message_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    closed: bool
    def __init__(self, id: _Optional[str] = ..., number: _Optional[int] = ..., title: _Optional[str] = ..., status: _Optional[str] = ..., last_message_preview: _Optional[str] = ..., last_message_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., closed: _Optional[bool] = ...) -> None: ...

class PortalSupportMessage(_message.Message):
    __slots__ = ("author_name", "from_me", "content", "created_at")
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    FROM_ME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    author_name: str
    from_me: bool
    content: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, author_name: _Optional[str] = ..., from_me: _Optional[bool] = ..., content: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListMySupportCasesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListMySupportCasesResponse(_message.Message):
    __slots__ = ("cases",)
    CASES_FIELD_NUMBER: _ClassVar[int]
    cases: _containers.RepeatedCompositeFieldContainer[PortalSupportCase]
    def __init__(self, cases: _Optional[_Iterable[_Union[PortalSupportCase, _Mapping]]] = ...) -> None: ...

class GetMySupportCaseRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetMySupportCaseResponse(_message.Message):
    __slots__ = ("case", "messages", "chat_contact_id", "chat_contact_key")
    CASE_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    CHAT_CONTACT_ID_FIELD_NUMBER: _ClassVar[int]
    CHAT_CONTACT_KEY_FIELD_NUMBER: _ClassVar[int]
    case: PortalSupportCase
    messages: _containers.RepeatedCompositeFieldContainer[PortalSupportMessage]
    chat_contact_id: str
    chat_contact_key: str
    def __init__(self, case: _Optional[_Union[PortalSupportCase, _Mapping]] = ..., messages: _Optional[_Iterable[_Union[PortalSupportMessage, _Mapping]]] = ..., chat_contact_id: _Optional[str] = ..., chat_contact_key: _Optional[str] = ...) -> None: ...

class LinkMySupportVisitorRequest(_message.Message):
    __slots__ = ("visitor_id", "visitor_key")
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_KEY_FIELD_NUMBER: _ClassVar[int]
    visitor_id: str
    visitor_key: str
    def __init__(self, visitor_id: _Optional[str] = ..., visitor_key: _Optional[str] = ...) -> None: ...

class LinkMySupportVisitorResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CreatePortalUserRequest(_message.Message):
    __slots__ = ("person_id", "email", "password", "name")
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    person_id: str
    email: str
    password: str
    name: str
    def __init__(self, person_id: _Optional[str] = ..., email: _Optional[str] = ..., password: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class CreatePortalUserResponse(_message.Message):
    __slots__ = ("user", "temp_password")
    USER_FIELD_NUMBER: _ClassVar[int]
    TEMP_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    user: PortalUserAdmin
    temp_password: str
    def __init__(self, user: _Optional[_Union[PortalUserAdmin, _Mapping]] = ..., temp_password: _Optional[str] = ...) -> None: ...

class PortalUserCandidate(_message.Message):
    __slots__ = ("person_id", "name", "email")
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    person_id: str
    name: str
    email: str
    def __init__(self, person_id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ...) -> None: ...

class ListPortalUserCandidatesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListPortalUserCandidatesResponse(_message.Message):
    __slots__ = ("candidates", "without_email")
    CANDIDATES_FIELD_NUMBER: _ClassVar[int]
    WITHOUT_EMAIL_FIELD_NUMBER: _ClassVar[int]
    candidates: _containers.RepeatedCompositeFieldContainer[PortalUserCandidate]
    without_email: int
    def __init__(self, candidates: _Optional[_Iterable[_Union[PortalUserCandidate, _Mapping]]] = ..., without_email: _Optional[int] = ...) -> None: ...

class CreatePortalUsersInBatchRequest(_message.Message):
    __slots__ = ("person_ids", "send_invite")
    PERSON_IDS_FIELD_NUMBER: _ClassVar[int]
    SEND_INVITE_FIELD_NUMBER: _ClassVar[int]
    person_ids: _containers.RepeatedScalarFieldContainer[str]
    send_invite: bool
    def __init__(self, person_ids: _Optional[_Iterable[str]] = ..., send_invite: _Optional[bool] = ...) -> None: ...

class PortalUserBatchFailure(_message.Message):
    __slots__ = ("person_id", "name", "reason")
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    person_id: str
    name: str
    reason: str
    def __init__(self, person_id: _Optional[str] = ..., name: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CreatePortalUsersInBatchResponse(_message.Message):
    __slots__ = ("created", "invites_sent", "failures")
    CREATED_FIELD_NUMBER: _ClassVar[int]
    INVITES_SENT_FIELD_NUMBER: _ClassVar[int]
    FAILURES_FIELD_NUMBER: _ClassVar[int]
    created: int
    invites_sent: int
    failures: _containers.RepeatedCompositeFieldContainer[PortalUserBatchFailure]
    def __init__(self, created: _Optional[int] = ..., invites_sent: _Optional[int] = ..., failures: _Optional[_Iterable[_Union[PortalUserBatchFailure, _Mapping]]] = ...) -> None: ...

class ListPortalUsersRequest(_message.Message):
    __slots__ = ("filter",)
    FILTER_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListPortalUsersResponse(_message.Message):
    __slots__ = ("users",)
    USERS_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedCompositeFieldContainer[PortalUserAdmin]
    def __init__(self, users: _Optional[_Iterable[_Union[PortalUserAdmin, _Mapping]]] = ...) -> None: ...

class GetPortalUserRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetPortalUserResponse(_message.Message):
    __slots__ = ("user",)
    USER_FIELD_NUMBER: _ClassVar[int]
    user: PortalUserAdmin
    def __init__(self, user: _Optional[_Union[PortalUserAdmin, _Mapping]] = ...) -> None: ...

class UpdatePortalUserRequest(_message.Message):
    __slots__ = ("id", "person_id", "password")
    ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    id: str
    person_id: str
    password: str
    def __init__(self, id: _Optional[str] = ..., person_id: _Optional[str] = ..., password: _Optional[str] = ...) -> None: ...

class UpdatePortalUserResponse(_message.Message):
    __slots__ = ("user",)
    USER_FIELD_NUMBER: _ClassVar[int]
    user: PortalUserAdmin
    def __init__(self, user: _Optional[_Union[PortalUserAdmin, _Mapping]] = ...) -> None: ...

class DeletePortalUserRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class DeletePortalUserResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BlockPortalUserRequest(_message.Message):
    __slots__ = ("id", "block")
    ID_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FIELD_NUMBER: _ClassVar[int]
    id: str
    block: bool
    def __init__(self, id: _Optional[str] = ..., block: _Optional[bool] = ...) -> None: ...

class BlockPortalUserResponse(_message.Message):
    __slots__ = ("user",)
    USER_FIELD_NUMBER: _ClassVar[int]
    user: PortalUserAdmin
    def __init__(self, user: _Optional[_Union[PortalUserAdmin, _Mapping]] = ...) -> None: ...

class LinkPortalUserRequest(_message.Message):
    __slots__ = ("id", "person_id", "email", "cpf_cnpj", "usuario_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    USUARIO_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    person_id: str
    email: str
    cpf_cnpj: str
    usuario_id: str
    def __init__(self, id: _Optional[str] = ..., person_id: _Optional[str] = ..., email: _Optional[str] = ..., cpf_cnpj: _Optional[str] = ..., usuario_id: _Optional[str] = ...) -> None: ...

class LinkPortalUserResponse(_message.Message):
    __slots__ = ("user",)
    USER_FIELD_NUMBER: _ClassVar[int]
    user: PortalUserAdmin
    def __init__(self, user: _Optional[_Union[PortalUserAdmin, _Mapping]] = ...) -> None: ...

class UnlinkPortalUserRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class UnlinkPortalUserResponse(_message.Message):
    __slots__ = ("user",)
    USER_FIELD_NUMBER: _ClassVar[int]
    user: PortalUserAdmin
    def __init__(self, user: _Optional[_Union[PortalUserAdmin, _Mapping]] = ...) -> None: ...

class PortalUserAdmin(_message.Message):
    __slots__ = ("id", "name", "email", "person_id", "person_name", "status", "last_access", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_NAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LAST_ACCESS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    email: str
    person_id: str
    person_name: str
    status: str
    last_access: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., person_id: _Optional[str] = ..., person_name: _Optional[str] = ..., status: _Optional[str] = ..., last_access: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class BookingProfessional(_message.Message):
    __slots__ = ("resourceId", "name", "description", "color", "scheduleId", "scheduleName", "defaultDurationMinutes", "books_by_shift", "services")
    RESOURCEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    SCHEDULENAME_FIELD_NUMBER: _ClassVar[int]
    DEFAULTDURATIONMINUTES_FIELD_NUMBER: _ClassVar[int]
    BOOKS_BY_SHIFT_FIELD_NUMBER: _ClassVar[int]
    SERVICES_FIELD_NUMBER: _ClassVar[int]
    resourceId: str
    name: str
    description: str
    color: str
    scheduleId: str
    scheduleName: str
    defaultDurationMinutes: int
    books_by_shift: bool
    services: _containers.RepeatedCompositeFieldContainer[BookingService]
    def __init__(self, resourceId: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., color: _Optional[str] = ..., scheduleId: _Optional[str] = ..., scheduleName: _Optional[str] = ..., defaultDurationMinutes: _Optional[int] = ..., books_by_shift: _Optional[bool] = ..., services: _Optional[_Iterable[_Union[BookingService, _Mapping]]] = ...) -> None: ...

class BookingService(_message.Message):
    __slots__ = ("id", "name", "price", "duration_minutes")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    DURATION_MINUTES_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    price: float
    duration_minutes: int
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., price: _Optional[float] = ..., duration_minutes: _Optional[int] = ...) -> None: ...

class ListPublicBookingProfessionalsRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class CreatePublicAppointmentRequest(_message.Message):
    __slots__ = ("org_id", "appointment", "customer", "captcha_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    APPOINTMENT_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_FIELD_NUMBER: _ClassVar[int]
    CAPTCHA_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    appointment: CreateMyAppointmentRequest
    customer: PortalCustomer
    captcha_token: str
    def __init__(self, org_id: _Optional[str] = ..., appointment: _Optional[_Union[CreateMyAppointmentRequest, _Mapping]] = ..., customer: _Optional[_Union[PortalCustomer, _Mapping]] = ..., captcha_token: _Optional[str] = ...) -> None: ...

class BookingActor(_message.Message):
    __slots__ = ("person_id", "case_id")
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    person_id: str
    case_id: str
    def __init__(self, person_id: _Optional[str] = ..., case_id: _Optional[str] = ...) -> None: ...

class ListBookingProfessionalsRequest(_message.Message):
    __slots__ = ("actor",)
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    actor: BookingActor
    def __init__(self, actor: _Optional[_Union[BookingActor, _Mapping]] = ...) -> None: ...

class ListBookingProfessionalsResponse(_message.Message):
    __slots__ = ("professionals",)
    PROFESSIONALS_FIELD_NUMBER: _ClassVar[int]
    professionals: _containers.RepeatedCompositeFieldContainer[BookingProfessional]
    def __init__(self, professionals: _Optional[_Iterable[_Union[BookingProfessional, _Mapping]]] = ...) -> None: ...

class BookingSlot(_message.Message):
    __slots__ = ("startTime", "endTime", "shift")
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    ENDTIME_FIELD_NUMBER: _ClassVar[int]
    SHIFT_FIELD_NUMBER: _ClassVar[int]
    startTime: _timestamp_pb2.Timestamp
    endTime: _timestamp_pb2.Timestamp
    shift: str
    def __init__(self, startTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., shift: _Optional[str] = ...) -> None: ...

class ListBookingSlotsRequest(_message.Message):
    __slots__ = ("resourceId", "date", "durationMinutes", "actor", "service_id")
    RESOURCEID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    DURATIONMINUTES_FIELD_NUMBER: _ClassVar[int]
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    resourceId: str
    date: str
    durationMinutes: int
    actor: BookingActor
    service_id: str
    def __init__(self, resourceId: _Optional[str] = ..., date: _Optional[str] = ..., durationMinutes: _Optional[int] = ..., actor: _Optional[_Union[BookingActor, _Mapping]] = ..., service_id: _Optional[str] = ...) -> None: ...

class ListBookingSlotsResponse(_message.Message):
    __slots__ = ("slots", "closed_reason")
    SLOTS_FIELD_NUMBER: _ClassVar[int]
    CLOSED_REASON_FIELD_NUMBER: _ClassVar[int]
    slots: _containers.RepeatedCompositeFieldContainer[BookingSlot]
    closed_reason: str
    def __init__(self, slots: _Optional[_Iterable[_Union[BookingSlot, _Mapping]]] = ..., closed_reason: _Optional[str] = ...) -> None: ...

class PortalAppointment(_message.Message):
    __slots__ = ("id", "title", "professionalName", "scheduleName", "startTime", "endTime", "status", "location", "notes", "cancelable", "service_name", "resource_id", "service_id", "series_id", "reschedulable", "order_id", "order_number", "amount", "paid_amount", "checkout_url", "payment_deadline")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    PROFESSIONALNAME_FIELD_NUMBER: _ClassVar[int]
    SCHEDULENAME_FIELD_NUMBER: _ClassVar[int]
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    ENDTIME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    CANCELABLE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    SERIES_ID_FIELD_NUMBER: _ClassVar[int]
    RESCHEDULABLE_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    PAID_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CHECKOUT_URL_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_DEADLINE_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    professionalName: str
    scheduleName: str
    startTime: _timestamp_pb2.Timestamp
    endTime: _timestamp_pb2.Timestamp
    status: str
    location: str
    notes: str
    cancelable: bool
    service_name: str
    resource_id: str
    service_id: str
    series_id: str
    reschedulable: bool
    order_id: str
    order_number: int
    amount: float
    paid_amount: float
    checkout_url: str
    payment_deadline: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., professionalName: _Optional[str] = ..., scheduleName: _Optional[str] = ..., startTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., endTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., status: _Optional[str] = ..., location: _Optional[str] = ..., notes: _Optional[str] = ..., cancelable: _Optional[bool] = ..., service_name: _Optional[str] = ..., resource_id: _Optional[str] = ..., service_id: _Optional[str] = ..., series_id: _Optional[str] = ..., reschedulable: _Optional[bool] = ..., order_id: _Optional[str] = ..., order_number: _Optional[int] = ..., amount: _Optional[float] = ..., paid_amount: _Optional[float] = ..., checkout_url: _Optional[str] = ..., payment_deadline: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListMyResourcesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListMyResourcesResponse(_message.Message):
    __slots__ = ("resources",)
    RESOURCES_FIELD_NUMBER: _ClassVar[int]
    resources: _containers.RepeatedCompositeFieldContainer[PortalResource]
    def __init__(self, resources: _Optional[_Iterable[_Union[PortalResource, _Mapping]]] = ...) -> None: ...

class PortalResource(_message.Message):
    __slots__ = ("id", "name", "schedule_name", "person_name", "bookable_on_portal", "availability")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_NAME_FIELD_NUMBER: _ClassVar[int]
    PERSON_NAME_FIELD_NUMBER: _ClassVar[int]
    BOOKABLE_ON_PORTAL_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    schedule_name: str
    person_name: str
    bookable_on_portal: bool
    availability: _containers.RepeatedCompositeFieldContainer[PortalAvailabilityRule]
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., schedule_name: _Optional[str] = ..., person_name: _Optional[str] = ..., bookable_on_portal: _Optional[bool] = ..., availability: _Optional[_Iterable[_Union[PortalAvailabilityRule, _Mapping]]] = ...) -> None: ...

class PortalAvailabilityRule(_message.Message):
    __slots__ = ("day_of_week", "start_time", "end_time", "active")
    DAY_OF_WEEK_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    day_of_week: str
    start_time: str
    end_time: str
    active: bool
    def __init__(self, day_of_week: _Optional[str] = ..., start_time: _Optional[str] = ..., end_time: _Optional[str] = ..., active: _Optional[bool] = ...) -> None: ...

class ListMyAgendaRequest(_message.Message):
    __slots__ = ("start", "end", "resource_id")
    START_FIELD_NUMBER: _ClassVar[int]
    END_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    start: _timestamp_pb2.Timestamp
    end: _timestamp_pb2.Timestamp
    resource_id: str
    def __init__(self, start: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., resource_id: _Optional[str] = ...) -> None: ...

class ListMyAgendaResponse(_message.Message):
    __slots__ = ("events",)
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    events: _containers.RepeatedCompositeFieldContainer[PortalAgendaEvent]
    def __init__(self, events: _Optional[_Iterable[_Union[PortalAgendaEvent, _Mapping]]] = ...) -> None: ...

class PortalAgendaEvent(_message.Message):
    __slots__ = ("id", "title", "customer_name", "resource_id", "resource_name", "start_time", "end_time", "status", "service_name", "notes")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    customer_name: str
    resource_id: str
    resource_name: str
    start_time: _timestamp_pb2.Timestamp
    end_time: _timestamp_pb2.Timestamp
    status: str
    service_name: str
    notes: str
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., customer_name: _Optional[str] = ..., resource_id: _Optional[str] = ..., resource_name: _Optional[str] = ..., start_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., status: _Optional[str] = ..., service_name: _Optional[str] = ..., notes: _Optional[str] = ...) -> None: ...

class UpdateMyAvailabilityRequest(_message.Message):
    __slots__ = ("resource_id", "availability")
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    resource_id: str
    availability: _containers.RepeatedCompositeFieldContainer[PortalAvailabilityRule]
    def __init__(self, resource_id: _Optional[str] = ..., availability: _Optional[_Iterable[_Union[PortalAvailabilityRule, _Mapping]]] = ...) -> None: ...

class UpdateMyAvailabilityResponse(_message.Message):
    __slots__ = ("resource",)
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    resource: PortalResource
    def __init__(self, resource: _Optional[_Union[PortalResource, _Mapping]] = ...) -> None: ...

class CreateMyAppointmentRequest(_message.Message):
    __slots__ = ("resourceId", "startTime", "durationMinutes", "notes", "service_id", "actor", "recurrence")
    RESOURCEID_FIELD_NUMBER: _ClassVar[int]
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    DURATIONMINUTES_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_FIELD_NUMBER: _ClassVar[int]
    resourceId: str
    startTime: _timestamp_pb2.Timestamp
    durationMinutes: int
    notes: str
    service_id: str
    actor: BookingActor
    recurrence: _event_pb2.Recurrence
    def __init__(self, resourceId: _Optional[str] = ..., startTime: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., durationMinutes: _Optional[int] = ..., notes: _Optional[str] = ..., service_id: _Optional[str] = ..., actor: _Optional[_Union[BookingActor, _Mapping]] = ..., recurrence: _Optional[_Union[_event_pb2.Recurrence, _Mapping]] = ...) -> None: ...

class CreateMyAppointmentResponse(_message.Message):
    __slots__ = ("appointment", "repeated_count", "skipped")
    APPOINTMENT_FIELD_NUMBER: _ClassVar[int]
    REPEATED_COUNT_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_FIELD_NUMBER: _ClassVar[int]
    appointment: PortalAppointment
    repeated_count: int
    skipped: _containers.RepeatedCompositeFieldContainer[_event_pb2.SkippedOccurrence]
    def __init__(self, appointment: _Optional[_Union[PortalAppointment, _Mapping]] = ..., repeated_count: _Optional[int] = ..., skipped: _Optional[_Iterable[_Union[_event_pb2.SkippedOccurrence, _Mapping]]] = ...) -> None: ...

class ListMyAppointmentsRequest(_message.Message):
    __slots__ = ("includePast", "actor")
    INCLUDEPAST_FIELD_NUMBER: _ClassVar[int]
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    includePast: bool
    actor: BookingActor
    def __init__(self, includePast: _Optional[bool] = ..., actor: _Optional[_Union[BookingActor, _Mapping]] = ...) -> None: ...

class ListMyAppointmentsResponse(_message.Message):
    __slots__ = ("appointments",)
    APPOINTMENTS_FIELD_NUMBER: _ClassVar[int]
    appointments: _containers.RepeatedCompositeFieldContainer[PortalAppointment]
    def __init__(self, appointments: _Optional[_Iterable[_Union[PortalAppointment, _Mapping]]] = ...) -> None: ...

class CancelMyAppointmentRequest(_message.Message):
    __slots__ = ("id", "reason", "actor", "whole_series")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    WHOLE_SERIES_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    actor: BookingActor
    whole_series: bool
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ..., actor: _Optional[_Union[BookingActor, _Mapping]] = ..., whole_series: _Optional[bool] = ...) -> None: ...

class CancelMyAppointmentResponse(_message.Message):
    __slots__ = ("appointment", "series_cancelled")
    APPOINTMENT_FIELD_NUMBER: _ClassVar[int]
    SERIES_CANCELLED_FIELD_NUMBER: _ClassVar[int]
    appointment: PortalAppointment
    series_cancelled: int
    def __init__(self, appointment: _Optional[_Union[PortalAppointment, _Mapping]] = ..., series_cancelled: _Optional[int] = ...) -> None: ...

class RescheduleMyAppointmentRequest(_message.Message):
    __slots__ = ("id", "start_time", "actor")
    ID_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    id: str
    start_time: _timestamp_pb2.Timestamp
    actor: BookingActor
    def __init__(self, id: _Optional[str] = ..., start_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., actor: _Optional[_Union[BookingActor, _Mapping]] = ...) -> None: ...

class RescheduleMyAppointmentResponse(_message.Message):
    __slots__ = ("appointment",)
    APPOINTMENT_FIELD_NUMBER: _ClassVar[int]
    appointment: PortalAppointment
    def __init__(self, appointment: _Optional[_Union[PortalAppointment, _Mapping]] = ...) -> None: ...
