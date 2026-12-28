import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class HeroTemplate(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HERO_TEMPLATE_CAROUSEL: _ClassVar[HeroTemplate]
    HERO_TEMPLATE_FULLSCREEN: _ClassVar[HeroTemplate]
    HERO_TEMPLATE_SPLIT: _ClassVar[HeroTemplate]
    HERO_TEMPLATE_MINIMAL: _ClassVar[HeroTemplate]

class FooterTemplate(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FOOTER_TEMPLATE_FOUR_COLUMN: _ClassVar[FooterTemplate]
    FOOTER_TEMPLATE_TWO_COLUMN: _ClassVar[FooterTemplate]
    FOOTER_TEMPLATE_MINIMAL: _ClassVar[FooterTemplate]

class SectionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SECTION_TYPE_HERO: _ClassVar[SectionType]
    SECTION_TYPE_CATEGORIES: _ClassVar[SectionType]
    SECTION_TYPE_FEATURED_PRODUCTS: _ClassVar[SectionType]
    SECTION_TYPE_ALL_PRODUCTS: _ClassVar[SectionType]
    SECTION_TYPE_SERVICES: _ClassVar[SectionType]
    SECTION_TYPE_BENEFITS: _ClassVar[SectionType]
    SECTION_TYPE_NEWSLETTER: _ClassVar[SectionType]
    SECTION_TYPE_CUSTOM_HTML: _ClassVar[SectionType]
    SECTION_TYPE_BANNER_ROW: _ClassVar[SectionType]
    SECTION_TYPE_TESTIMONIALS: _ClassVar[SectionType]
    SECTION_TYPE_ALL_SERVICES: _ClassVar[SectionType]

class SectionTemplate(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SECTION_TEMPLATE_DEFAULT: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_GRID_4COL: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_GRID_3COL: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_CAROUSEL_ROW: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_CAT_SCROLL: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_CAT_GRID: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_CAT_HERO: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_CAT_TILE: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_CAT_CIRCULAR: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_CAT_SPLIT: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_BENEFITS_STRIP: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_BENEFITS_BOXED: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_NEWSLETTER_GRADIENT: _ClassVar[SectionTemplate]
    SECTION_TEMPLATE_NEWSLETTER_MINIMAL: _ClassVar[SectionTemplate]

class CatalogFilterMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATALOG_FILTER_MODE_ALL: _ClassVar[CatalogFilterMode]
    CATALOG_FILTER_MODE_CURATED: _ClassVar[CatalogFilterMode]

class CatalogItemTypes(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATALOG_ITEM_TYPES_BOTH: _ClassVar[CatalogItemTypes]
    CATALOG_ITEM_TYPES_PRODUCT_ONLY: _ClassVar[CatalogItemTypes]
    CATALOG_ITEM_TYPES_SERVICE_ONLY: _ClassVar[CatalogItemTypes]

class CatalogLayoutMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATALOG_LAYOUT_MODE_FULL_STORE: _ClassVar[CatalogLayoutMode]
    CATALOG_LAYOUT_MODE_PRODUCTS_ONLY: _ClassVar[CatalogLayoutMode]

class CatalogSearchPosition(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATALOG_SEARCH_POSITION_HEADER: _ClassVar[CatalogSearchPosition]
    CATALOG_SEARCH_POSITION_CATALOG_TOP: _ClassVar[CatalogSearchPosition]
    CATALOG_SEARCH_POSITION_HIDDEN: _ClassVar[CatalogSearchPosition]

class CatalogLoadMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATALOG_LOAD_MODE_PAGINATION: _ClassVar[CatalogLoadMode]
    CATALOG_LOAD_MODE_INFINITE_SCROLL: _ClassVar[CatalogLoadMode]

class CategorySortMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATEGORY_SORT_MODE_NAME: _ClassVar[CategorySortMode]
    CATEGORY_SORT_MODE_CODE: _ClassVar[CategorySortMode]
    CATEGORY_SORT_MODE_CREATED_AT: _ClassVar[CategorySortMode]

class Layout(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LAYOUT_DEFAULT: _ClassVar[Layout]
    LAYOUT_MODERN: _ClassVar[Layout]
    LAYOUT_MINIMAL: _ClassVar[Layout]
    LAYOUT_CUSTOM: _ClassVar[Layout]

class ItemDisplayMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ITEM_DISPLAY_MODE_PRODUCT_AND_SERVICE: _ClassVar[ItemDisplayMode]
    ITEM_DISPLAY_MODE_PRODUCT: _ClassVar[ItemDisplayMode]
    ITEM_DISPLAY_MODE_SERVICE: _ClassVar[ItemDisplayMode]

class PriceDisplayMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PRICE_DISPLAY_AVISTA: _ClassVar[PriceDisplayMode]
    PRICE_DISPLAY_APRAZO: _ClassVar[PriceDisplayMode]
    PRICE_DISPLAY_BOTH: _ClassVar[PriceDisplayMode]

class DeliveryType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DELIVERY_TYPE_UNSPECIFIED: _ClassVar[DeliveryType]
    DELIVERY_TYPE_PICKUP: _ClassVar[DeliveryType]
    DELIVERY_TYPE_DELIVERY: _ClassVar[DeliveryType]
    DELIVERY_TYPE_BOTH: _ClassVar[DeliveryType]

class ShippingCalculationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SHIPPING_CALCULATION_FIXED: _ClassVar[ShippingCalculationType]
    SHIPPING_CALCULATION_BY_ZONE: _ClassVar[ShippingCalculationType]
    SHIPPING_CALCULATION_BY_WEIGHT: _ClassVar[ShippingCalculationType]
    SHIPPING_CALCULATION_FREE_ABOVE: _ClassVar[ShippingCalculationType]
    SHIPPING_CALCULATION_CORREIOS: _ClassVar[ShippingCalculationType]

class PaymentMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PAYMENT_MODE_UNSPECIFIED: _ClassVar[PaymentMode]
    PAYMENT_MODE_BOTH: _ClassVar[PaymentMode]
    PAYMENT_MODE_ONLINE_ONLY: _ClassVar[PaymentMode]
    PAYMENT_MODE_OFFLINE_ONLY: _ClassVar[PaymentMode]

class LocaleCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOCALE_CODE_PT_BR: _ClassVar[LocaleCode]
    LOCALE_CODE_EN_US: _ClassVar[LocaleCode]

class CurrencyCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CURRENCY_CODE_BRL: _ClassVar[CurrencyCode]
    CURRENCY_CODE_USD: _ClassVar[CurrencyCode]

class BenefitLinkType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BENEFIT_LINK_TYPE_NONE: _ClassVar[BenefitLinkType]
    BENEFIT_LINK_TYPE_DELIVERY: _ClassVar[BenefitLinkType]
    BENEFIT_LINK_TYPE_PAYMENT: _ClassVar[BenefitLinkType]
    BENEFIT_LINK_TYPE_SUPPORT: _ClassVar[BenefitLinkType]
    BENEFIT_LINK_TYPE_RETURNS: _ClassVar[BenefitLinkType]

class ImportMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    IMPORT_MODE_UNSPECIFIED: _ClassVar[ImportMode]
    IMPORT_MODE_CREATE: _ClassVar[ImportMode]
    IMPORT_MODE_REPLACE: _ClassVar[ImportMode]
HERO_TEMPLATE_CAROUSEL: HeroTemplate
HERO_TEMPLATE_FULLSCREEN: HeroTemplate
HERO_TEMPLATE_SPLIT: HeroTemplate
HERO_TEMPLATE_MINIMAL: HeroTemplate
FOOTER_TEMPLATE_FOUR_COLUMN: FooterTemplate
FOOTER_TEMPLATE_TWO_COLUMN: FooterTemplate
FOOTER_TEMPLATE_MINIMAL: FooterTemplate
SECTION_TYPE_HERO: SectionType
SECTION_TYPE_CATEGORIES: SectionType
SECTION_TYPE_FEATURED_PRODUCTS: SectionType
SECTION_TYPE_ALL_PRODUCTS: SectionType
SECTION_TYPE_SERVICES: SectionType
SECTION_TYPE_BENEFITS: SectionType
SECTION_TYPE_NEWSLETTER: SectionType
SECTION_TYPE_CUSTOM_HTML: SectionType
SECTION_TYPE_BANNER_ROW: SectionType
SECTION_TYPE_TESTIMONIALS: SectionType
SECTION_TYPE_ALL_SERVICES: SectionType
SECTION_TEMPLATE_DEFAULT: SectionTemplate
SECTION_TEMPLATE_GRID_4COL: SectionTemplate
SECTION_TEMPLATE_GRID_3COL: SectionTemplate
SECTION_TEMPLATE_CAROUSEL_ROW: SectionTemplate
SECTION_TEMPLATE_CAT_SCROLL: SectionTemplate
SECTION_TEMPLATE_CAT_GRID: SectionTemplate
SECTION_TEMPLATE_CAT_HERO: SectionTemplate
SECTION_TEMPLATE_CAT_TILE: SectionTemplate
SECTION_TEMPLATE_CAT_CIRCULAR: SectionTemplate
SECTION_TEMPLATE_CAT_SPLIT: SectionTemplate
SECTION_TEMPLATE_BENEFITS_STRIP: SectionTemplate
SECTION_TEMPLATE_BENEFITS_BOXED: SectionTemplate
SECTION_TEMPLATE_NEWSLETTER_GRADIENT: SectionTemplate
SECTION_TEMPLATE_NEWSLETTER_MINIMAL: SectionTemplate
CATALOG_FILTER_MODE_ALL: CatalogFilterMode
CATALOG_FILTER_MODE_CURATED: CatalogFilterMode
CATALOG_ITEM_TYPES_BOTH: CatalogItemTypes
CATALOG_ITEM_TYPES_PRODUCT_ONLY: CatalogItemTypes
CATALOG_ITEM_TYPES_SERVICE_ONLY: CatalogItemTypes
CATALOG_LAYOUT_MODE_FULL_STORE: CatalogLayoutMode
CATALOG_LAYOUT_MODE_PRODUCTS_ONLY: CatalogLayoutMode
CATALOG_SEARCH_POSITION_HEADER: CatalogSearchPosition
CATALOG_SEARCH_POSITION_CATALOG_TOP: CatalogSearchPosition
CATALOG_SEARCH_POSITION_HIDDEN: CatalogSearchPosition
CATALOG_LOAD_MODE_PAGINATION: CatalogLoadMode
CATALOG_LOAD_MODE_INFINITE_SCROLL: CatalogLoadMode
CATEGORY_SORT_MODE_NAME: CategorySortMode
CATEGORY_SORT_MODE_CODE: CategorySortMode
CATEGORY_SORT_MODE_CREATED_AT: CategorySortMode
LAYOUT_DEFAULT: Layout
LAYOUT_MODERN: Layout
LAYOUT_MINIMAL: Layout
LAYOUT_CUSTOM: Layout
ITEM_DISPLAY_MODE_PRODUCT_AND_SERVICE: ItemDisplayMode
ITEM_DISPLAY_MODE_PRODUCT: ItemDisplayMode
ITEM_DISPLAY_MODE_SERVICE: ItemDisplayMode
PRICE_DISPLAY_AVISTA: PriceDisplayMode
PRICE_DISPLAY_APRAZO: PriceDisplayMode
PRICE_DISPLAY_BOTH: PriceDisplayMode
DELIVERY_TYPE_UNSPECIFIED: DeliveryType
DELIVERY_TYPE_PICKUP: DeliveryType
DELIVERY_TYPE_DELIVERY: DeliveryType
DELIVERY_TYPE_BOTH: DeliveryType
SHIPPING_CALCULATION_FIXED: ShippingCalculationType
SHIPPING_CALCULATION_BY_ZONE: ShippingCalculationType
SHIPPING_CALCULATION_BY_WEIGHT: ShippingCalculationType
SHIPPING_CALCULATION_FREE_ABOVE: ShippingCalculationType
SHIPPING_CALCULATION_CORREIOS: ShippingCalculationType
PAYMENT_MODE_UNSPECIFIED: PaymentMode
PAYMENT_MODE_BOTH: PaymentMode
PAYMENT_MODE_ONLINE_ONLY: PaymentMode
PAYMENT_MODE_OFFLINE_ONLY: PaymentMode
LOCALE_CODE_PT_BR: LocaleCode
LOCALE_CODE_EN_US: LocaleCode
CURRENCY_CODE_BRL: CurrencyCode
CURRENCY_CODE_USD: CurrencyCode
BENEFIT_LINK_TYPE_NONE: BenefitLinkType
BENEFIT_LINK_TYPE_DELIVERY: BenefitLinkType
BENEFIT_LINK_TYPE_PAYMENT: BenefitLinkType
BENEFIT_LINK_TYPE_SUPPORT: BenefitLinkType
BENEFIT_LINK_TYPE_RETURNS: BenefitLinkType
IMPORT_MODE_UNSPECIFIED: ImportMode
IMPORT_MODE_CREATE: ImportMode
IMPORT_MODE_REPLACE: ImportMode

class EcommerceDashboardRequest(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: str
    def __init__(self, to: _Optional[str] = ..., **kwargs) -> None: ...

class EcommerceAbandonedCartsRequest(_message.Message):
    __slots__ = ("to", "page", "page_size")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    to: str
    page: int
    page_size: int
    def __init__(self, to: _Optional[str] = ..., page: _Optional[int] = ..., page_size: _Optional[int] = ..., **kwargs) -> None: ...

class HeroConfig(_message.Message):
    __slots__ = ("template", "show_cta_button", "cta_label", "cta_url", "overlay_opacity", "autoplay", "autoplay_interval", "height")
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    SHOW_CTA_BUTTON_FIELD_NUMBER: _ClassVar[int]
    CTA_LABEL_FIELD_NUMBER: _ClassVar[int]
    CTA_URL_FIELD_NUMBER: _ClassVar[int]
    OVERLAY_OPACITY_FIELD_NUMBER: _ClassVar[int]
    AUTOPLAY_FIELD_NUMBER: _ClassVar[int]
    AUTOPLAY_INTERVAL_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    template: HeroTemplate
    show_cta_button: bool
    cta_label: str
    cta_url: str
    overlay_opacity: str
    autoplay: bool
    autoplay_interval: int
    height: str
    def __init__(self, template: _Optional[_Union[HeroTemplate, str]] = ..., show_cta_button: _Optional[bool] = ..., cta_label: _Optional[str] = ..., cta_url: _Optional[str] = ..., overlay_opacity: _Optional[str] = ..., autoplay: _Optional[bool] = ..., autoplay_interval: _Optional[int] = ..., height: _Optional[str] = ...) -> None: ...

class FooterLink(_message.Message):
    __slots__ = ("label", "url", "external", "icon")
    LABEL_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    label: str
    url: str
    external: bool
    icon: str
    def __init__(self, label: _Optional[str] = ..., url: _Optional[str] = ..., external: _Optional[bool] = ..., icon: _Optional[str] = ...) -> None: ...

class FooterColumn(_message.Message):
    __slots__ = ("title", "links")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    LINKS_FIELD_NUMBER: _ClassVar[int]
    title: str
    links: _containers.RepeatedCompositeFieldContainer[FooterLink]
    def __init__(self, title: _Optional[str] = ..., links: _Optional[_Iterable[_Union[FooterLink, _Mapping]]] = ...) -> None: ...

class FooterConfig(_message.Message):
    __slots__ = ("template", "columns", "copyright_text", "show_payment_icons", "show_powered_by", "background_color", "text_color")
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    COPYRIGHT_TEXT_FIELD_NUMBER: _ClassVar[int]
    SHOW_PAYMENT_ICONS_FIELD_NUMBER: _ClassVar[int]
    SHOW_POWERED_BY_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_COLOR_FIELD_NUMBER: _ClassVar[int]
    TEXT_COLOR_FIELD_NUMBER: _ClassVar[int]
    template: FooterTemplate
    columns: _containers.RepeatedCompositeFieldContainer[FooterColumn]
    copyright_text: str
    show_payment_icons: bool
    show_powered_by: bool
    background_color: str
    text_color: str
    def __init__(self, template: _Optional[_Union[FooterTemplate, str]] = ..., columns: _Optional[_Iterable[_Union[FooterColumn, _Mapping]]] = ..., copyright_text: _Optional[str] = ..., show_payment_icons: _Optional[bool] = ..., show_powered_by: _Optional[bool] = ..., background_color: _Optional[str] = ..., text_color: _Optional[str] = ...) -> None: ...

class StoreSectionConfig(_message.Message):
    __slots__ = ("item_count", "title", "show_view_all", "max_categories", "banner_image_urls", "banner_link_urls", "html_content")
    ITEM_COUNT_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SHOW_VIEW_ALL_FIELD_NUMBER: _ClassVar[int]
    MAX_CATEGORIES_FIELD_NUMBER: _ClassVar[int]
    BANNER_IMAGE_URLS_FIELD_NUMBER: _ClassVar[int]
    BANNER_LINK_URLS_FIELD_NUMBER: _ClassVar[int]
    HTML_CONTENT_FIELD_NUMBER: _ClassVar[int]
    item_count: int
    title: str
    show_view_all: bool
    max_categories: int
    banner_image_urls: _containers.RepeatedScalarFieldContainer[str]
    banner_link_urls: _containers.RepeatedScalarFieldContainer[str]
    html_content: str
    def __init__(self, item_count: _Optional[int] = ..., title: _Optional[str] = ..., show_view_all: _Optional[bool] = ..., max_categories: _Optional[int] = ..., banner_image_urls: _Optional[_Iterable[str]] = ..., banner_link_urls: _Optional[_Iterable[str]] = ..., html_content: _Optional[str] = ...) -> None: ...

class StoreSection(_message.Message):
    __slots__ = ("id", "type", "title", "order", "is_active", "template", "config")
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    id: str
    type: SectionType
    title: str
    order: int
    is_active: bool
    template: SectionTemplate
    config: StoreSectionConfig
    def __init__(self, id: _Optional[str] = ..., type: _Optional[_Union[SectionType, str]] = ..., title: _Optional[str] = ..., order: _Optional[int] = ..., is_active: _Optional[bool] = ..., template: _Optional[_Union[SectionTemplate, str]] = ..., config: _Optional[_Union[StoreSectionConfig, _Mapping]] = ...) -> None: ...

class StoreCatalogFilter(_message.Message):
    __slots__ = ("mode", "item_types", "category_ids", "brand_ids", "product_ids", "service_ids", "search_query", "only_featured", "only_promotion", "only_in_stock", "price_min", "price_max")
    MODE_FIELD_NUMBER: _ClassVar[int]
    ITEM_TYPES_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_IDS_FIELD_NUMBER: _ClassVar[int]
    BRAND_IDS_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_IDS_FIELD_NUMBER: _ClassVar[int]
    SERVICE_IDS_FIELD_NUMBER: _ClassVar[int]
    SEARCH_QUERY_FIELD_NUMBER: _ClassVar[int]
    ONLY_FEATURED_FIELD_NUMBER: _ClassVar[int]
    ONLY_PROMOTION_FIELD_NUMBER: _ClassVar[int]
    ONLY_IN_STOCK_FIELD_NUMBER: _ClassVar[int]
    PRICE_MIN_FIELD_NUMBER: _ClassVar[int]
    PRICE_MAX_FIELD_NUMBER: _ClassVar[int]
    mode: CatalogFilterMode
    item_types: CatalogItemTypes
    category_ids: _containers.RepeatedScalarFieldContainer[str]
    brand_ids: _containers.RepeatedScalarFieldContainer[str]
    product_ids: _containers.RepeatedScalarFieldContainer[str]
    service_ids: _containers.RepeatedScalarFieldContainer[str]
    search_query: str
    only_featured: bool
    only_promotion: bool
    only_in_stock: bool
    price_min: float
    price_max: float
    def __init__(self, mode: _Optional[_Union[CatalogFilterMode, str]] = ..., item_types: _Optional[_Union[CatalogItemTypes, str]] = ..., category_ids: _Optional[_Iterable[str]] = ..., brand_ids: _Optional[_Iterable[str]] = ..., product_ids: _Optional[_Iterable[str]] = ..., service_ids: _Optional[_Iterable[str]] = ..., search_query: _Optional[str] = ..., only_featured: _Optional[bool] = ..., only_promotion: _Optional[bool] = ..., only_in_stock: _Optional[bool] = ..., price_min: _Optional[float] = ..., price_max: _Optional[float] = ...) -> None: ...

class CatalogDisplayConfig(_message.Message):
    __slots__ = ("layout_mode", "show_filters", "search_position", "load_mode", "category_sort_mode", "no_photo_product_icon", "no_photo_service_icon")
    LAYOUT_MODE_FIELD_NUMBER: _ClassVar[int]
    SHOW_FILTERS_FIELD_NUMBER: _ClassVar[int]
    SEARCH_POSITION_FIELD_NUMBER: _ClassVar[int]
    LOAD_MODE_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_SORT_MODE_FIELD_NUMBER: _ClassVar[int]
    NO_PHOTO_PRODUCT_ICON_FIELD_NUMBER: _ClassVar[int]
    NO_PHOTO_SERVICE_ICON_FIELD_NUMBER: _ClassVar[int]
    layout_mode: CatalogLayoutMode
    show_filters: bool
    search_position: CatalogSearchPosition
    load_mode: CatalogLoadMode
    category_sort_mode: CategorySortMode
    no_photo_product_icon: str
    no_photo_service_icon: str
    def __init__(self, layout_mode: _Optional[_Union[CatalogLayoutMode, str]] = ..., show_filters: _Optional[bool] = ..., search_position: _Optional[_Union[CatalogSearchPosition, str]] = ..., load_mode: _Optional[_Union[CatalogLoadMode, str]] = ..., category_sort_mode: _Optional[_Union[CategorySortMode, str]] = ..., no_photo_product_icon: _Optional[str] = ..., no_photo_service_icon: _Optional[str] = ...) -> None: ...

class LocalizationConfig(_message.Message):
    __slots__ = ("enabled", "default_locale", "supported_locales")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_LOCALE_FIELD_NUMBER: _ClassVar[int]
    SUPPORTED_LOCALES_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    default_locale: LocaleCode
    supported_locales: _containers.RepeatedScalarFieldContainer[LocaleCode]
    def __init__(self, enabled: _Optional[bool] = ..., default_locale: _Optional[_Union[LocaleCode, str]] = ..., supported_locales: _Optional[_Iterable[_Union[LocaleCode, str]]] = ...) -> None: ...

class CurrencyRate(_message.Message):
    __slots__ = ("currency", "rate_to_base", "updated_at", "updated_by")
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    RATE_TO_BASE_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    currency: CurrencyCode
    rate_to_base: float
    updated_at: _timestamp_pb2.Timestamp
    updated_by: str
    def __init__(self, currency: _Optional[_Union[CurrencyCode, str]] = ..., rate_to_base: _Optional[float] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_by: _Optional[str] = ...) -> None: ...

class CurrencyConfig(_message.Message):
    __slots__ = ("base_currency", "rates", "show_conversion_notice", "conversion_notice_text")
    BASE_CURRENCY_FIELD_NUMBER: _ClassVar[int]
    RATES_FIELD_NUMBER: _ClassVar[int]
    SHOW_CONVERSION_NOTICE_FIELD_NUMBER: _ClassVar[int]
    CONVERSION_NOTICE_TEXT_FIELD_NUMBER: _ClassVar[int]
    base_currency: CurrencyCode
    rates: _containers.RepeatedCompositeFieldContainer[CurrencyRate]
    show_conversion_notice: bool
    conversion_notice_text: str
    def __init__(self, base_currency: _Optional[_Union[CurrencyCode, str]] = ..., rates: _Optional[_Iterable[_Union[CurrencyRate, _Mapping]]] = ..., show_conversion_notice: _Optional[bool] = ..., conversion_notice_text: _Optional[str] = ...) -> None: ...

class CurrencyLocaleMapping(_message.Message):
    __slots__ = ("locale", "default_currency")
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_CURRENCY_FIELD_NUMBER: _ClassVar[int]
    locale: LocaleCode
    default_currency: CurrencyCode
    def __init__(self, locale: _Optional[_Union[LocaleCode, str]] = ..., default_currency: _Optional[_Union[CurrencyCode, str]] = ...) -> None: ...

class Ecommerce(_message.Message):
    __slots__ = ("id", "fields", "enabled", "store_slug", "layout", "item_display_mode", "show_products_count", "show_products_without_stock", "show_prices", "allow_out_of_stock_orders", "button_add_cart_label", "store_info", "theme", "schedule", "delivery", "seo", "banners", "featured_sections", "hero_config", "footer_config", "sections", "use_page_builder", "custom_layout", "checkout", "custom_config_json", "enabled_payment_methods", "google_analytics_id", "facebook_pixel_id", "price_display_mode", "show_reviews_section", "show_benefits_bar", "benefit_items", "enable_newsletter", "enable_customer_login", "enable_chat", "chat_provider", "chat_embed_code", "domain_id", "is_default", "catalog_filter", "catalog_display_config", "disable_coupons", "show_product_code", "payment_mode", "localization", "currency_config", "locale_currency_defaults")
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    STORE_SLUG_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_FIELD_NUMBER: _ClassVar[int]
    ITEM_DISPLAY_MODE_FIELD_NUMBER: _ClassVar[int]
    SHOW_PRODUCTS_COUNT_FIELD_NUMBER: _ClassVar[int]
    SHOW_PRODUCTS_WITHOUT_STOCK_FIELD_NUMBER: _ClassVar[int]
    SHOW_PRICES_FIELD_NUMBER: _ClassVar[int]
    ALLOW_OUT_OF_STOCK_ORDERS_FIELD_NUMBER: _ClassVar[int]
    BUTTON_ADD_CART_LABEL_FIELD_NUMBER: _ClassVar[int]
    STORE_INFO_FIELD_NUMBER: _ClassVar[int]
    THEME_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    SEO_FIELD_NUMBER: _ClassVar[int]
    BANNERS_FIELD_NUMBER: _ClassVar[int]
    FEATURED_SECTIONS_FIELD_NUMBER: _ClassVar[int]
    HERO_CONFIG_FIELD_NUMBER: _ClassVar[int]
    FOOTER_CONFIG_FIELD_NUMBER: _ClassVar[int]
    SECTIONS_FIELD_NUMBER: _ClassVar[int]
    USE_PAGE_BUILDER_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_LAYOUT_FIELD_NUMBER: _ClassVar[int]
    CHECKOUT_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_CONFIG_JSON_FIELD_NUMBER: _ClassVar[int]
    ENABLED_PAYMENT_METHODS_FIELD_NUMBER: _ClassVar[int]
    GOOGLE_ANALYTICS_ID_FIELD_NUMBER: _ClassVar[int]
    FACEBOOK_PIXEL_ID_FIELD_NUMBER: _ClassVar[int]
    PRICE_DISPLAY_MODE_FIELD_NUMBER: _ClassVar[int]
    SHOW_REVIEWS_SECTION_FIELD_NUMBER: _ClassVar[int]
    SHOW_BENEFITS_BAR_FIELD_NUMBER: _ClassVar[int]
    BENEFIT_ITEMS_FIELD_NUMBER: _ClassVar[int]
    ENABLE_NEWSLETTER_FIELD_NUMBER: _ClassVar[int]
    ENABLE_CUSTOMER_LOGIN_FIELD_NUMBER: _ClassVar[int]
    ENABLE_CHAT_FIELD_NUMBER: _ClassVar[int]
    CHAT_PROVIDER_FIELD_NUMBER: _ClassVar[int]
    CHAT_EMBED_CODE_FIELD_NUMBER: _ClassVar[int]
    DOMAIN_ID_FIELD_NUMBER: _ClassVar[int]
    IS_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    CATALOG_FILTER_FIELD_NUMBER: _ClassVar[int]
    CATALOG_DISPLAY_CONFIG_FIELD_NUMBER: _ClassVar[int]
    DISABLE_COUPONS_FIELD_NUMBER: _ClassVar[int]
    SHOW_PRODUCT_CODE_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_MODE_FIELD_NUMBER: _ClassVar[int]
    LOCALIZATION_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_CONFIG_FIELD_NUMBER: _ClassVar[int]
    LOCALE_CURRENCY_DEFAULTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    fields: _metadata_pb2.BasicFields
    enabled: bool
    store_slug: str
    layout: Layout
    item_display_mode: ItemDisplayMode
    show_products_count: bool
    show_products_without_stock: bool
    show_prices: bool
    allow_out_of_stock_orders: bool
    button_add_cart_label: str
    store_info: StoreInfo
    theme: ThemeConfig
    schedule: StoreSchedule
    delivery: DeliveryConfig
    seo: SEOConfig
    banners: _containers.RepeatedCompositeFieldContainer[Banner]
    featured_sections: _containers.RepeatedCompositeFieldContainer[FeaturedSection]
    hero_config: HeroConfig
    footer_config: FooterConfig
    sections: _containers.RepeatedCompositeFieldContainer[StoreSection]
    use_page_builder: bool
    custom_layout: CustomLayout
    checkout: CheckoutConfig
    custom_config_json: str
    enabled_payment_methods: _containers.RepeatedScalarFieldContainer[str]
    google_analytics_id: str
    facebook_pixel_id: str
    price_display_mode: PriceDisplayMode
    show_reviews_section: bool
    show_benefits_bar: bool
    benefit_items: _containers.RepeatedCompositeFieldContainer[BenefitItem]
    enable_newsletter: bool
    enable_customer_login: bool
    enable_chat: bool
    chat_provider: str
    chat_embed_code: str
    domain_id: str
    is_default: bool
    catalog_filter: StoreCatalogFilter
    catalog_display_config: CatalogDisplayConfig
    disable_coupons: bool
    show_product_code: bool
    payment_mode: PaymentMode
    localization: LocalizationConfig
    currency_config: CurrencyConfig
    locale_currency_defaults: _containers.RepeatedCompositeFieldContainer[CurrencyLocaleMapping]
    def __init__(self, id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., enabled: _Optional[bool] = ..., store_slug: _Optional[str] = ..., layout: _Optional[_Union[Layout, str]] = ..., item_display_mode: _Optional[_Union[ItemDisplayMode, str]] = ..., show_products_count: _Optional[bool] = ..., show_products_without_stock: _Optional[bool] = ..., show_prices: _Optional[bool] = ..., allow_out_of_stock_orders: _Optional[bool] = ..., button_add_cart_label: _Optional[str] = ..., store_info: _Optional[_Union[StoreInfo, _Mapping]] = ..., theme: _Optional[_Union[ThemeConfig, _Mapping]] = ..., schedule: _Optional[_Union[StoreSchedule, _Mapping]] = ..., delivery: _Optional[_Union[DeliveryConfig, _Mapping]] = ..., seo: _Optional[_Union[SEOConfig, _Mapping]] = ..., banners: _Optional[_Iterable[_Union[Banner, _Mapping]]] = ..., featured_sections: _Optional[_Iterable[_Union[FeaturedSection, _Mapping]]] = ..., hero_config: _Optional[_Union[HeroConfig, _Mapping]] = ..., footer_config: _Optional[_Union[FooterConfig, _Mapping]] = ..., sections: _Optional[_Iterable[_Union[StoreSection, _Mapping]]] = ..., use_page_builder: _Optional[bool] = ..., custom_layout: _Optional[_Union[CustomLayout, _Mapping]] = ..., checkout: _Optional[_Union[CheckoutConfig, _Mapping]] = ..., custom_config_json: _Optional[str] = ..., enabled_payment_methods: _Optional[_Iterable[str]] = ..., google_analytics_id: _Optional[str] = ..., facebook_pixel_id: _Optional[str] = ..., price_display_mode: _Optional[_Union[PriceDisplayMode, str]] = ..., show_reviews_section: _Optional[bool] = ..., show_benefits_bar: _Optional[bool] = ..., benefit_items: _Optional[_Iterable[_Union[BenefitItem, _Mapping]]] = ..., enable_newsletter: _Optional[bool] = ..., enable_customer_login: _Optional[bool] = ..., enable_chat: _Optional[bool] = ..., chat_provider: _Optional[str] = ..., chat_embed_code: _Optional[str] = ..., domain_id: _Optional[str] = ..., is_default: _Optional[bool] = ..., catalog_filter: _Optional[_Union[StoreCatalogFilter, _Mapping]] = ..., catalog_display_config: _Optional[_Union[CatalogDisplayConfig, _Mapping]] = ..., disable_coupons: _Optional[bool] = ..., show_product_code: _Optional[bool] = ..., payment_mode: _Optional[_Union[PaymentMode, str]] = ..., localization: _Optional[_Union[LocalizationConfig, _Mapping]] = ..., currency_config: _Optional[_Union[CurrencyConfig, _Mapping]] = ..., locale_currency_defaults: _Optional[_Iterable[_Union[CurrencyLocaleMapping, _Mapping]]] = ...) -> None: ...

class BenefitItem(_message.Message):
    __slots__ = ("icon", "title", "description", "link_type")
    ICON_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LINK_TYPE_FIELD_NUMBER: _ClassVar[int]
    icon: str
    title: str
    description: str
    link_type: BenefitLinkType
    def __init__(self, icon: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., link_type: _Optional[_Union[BenefitLinkType, str]] = ...) -> None: ...

class StoreInfo(_message.Message):
    __slots__ = ("store_name", "store_description", "logo_url", "favicon_url", "contact_email", "contact_phone", "whatsapp_number", "social_links", "item_label_plural", "item_icon", "service_icon", "category_icon", "hide_nav_icons")
    STORE_NAME_FIELD_NUMBER: _ClassVar[int]
    STORE_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LOGO_URL_FIELD_NUMBER: _ClassVar[int]
    FAVICON_URL_FIELD_NUMBER: _ClassVar[int]
    CONTACT_EMAIL_FIELD_NUMBER: _ClassVar[int]
    CONTACT_PHONE_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SOCIAL_LINKS_FIELD_NUMBER: _ClassVar[int]
    ITEM_LABEL_PLURAL_FIELD_NUMBER: _ClassVar[int]
    ITEM_ICON_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ICON_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_ICON_FIELD_NUMBER: _ClassVar[int]
    HIDE_NAV_ICONS_FIELD_NUMBER: _ClassVar[int]
    store_name: str
    store_description: str
    logo_url: str
    favicon_url: str
    contact_email: str
    contact_phone: str
    whatsapp_number: str
    social_links: SocialLinks
    item_label_plural: str
    item_icon: str
    service_icon: str
    category_icon: str
    hide_nav_icons: bool
    def __init__(self, store_name: _Optional[str] = ..., store_description: _Optional[str] = ..., logo_url: _Optional[str] = ..., favicon_url: _Optional[str] = ..., contact_email: _Optional[str] = ..., contact_phone: _Optional[str] = ..., whatsapp_number: _Optional[str] = ..., social_links: _Optional[_Union[SocialLinks, _Mapping]] = ..., item_label_plural: _Optional[str] = ..., item_icon: _Optional[str] = ..., service_icon: _Optional[str] = ..., category_icon: _Optional[str] = ..., hide_nav_icons: _Optional[bool] = ...) -> None: ...

class SocialLinks(_message.Message):
    __slots__ = ("instagram", "facebook", "twitter", "youtube", "tiktok", "linkedin")
    INSTAGRAM_FIELD_NUMBER: _ClassVar[int]
    FACEBOOK_FIELD_NUMBER: _ClassVar[int]
    TWITTER_FIELD_NUMBER: _ClassVar[int]
    YOUTUBE_FIELD_NUMBER: _ClassVar[int]
    TIKTOK_FIELD_NUMBER: _ClassVar[int]
    LINKEDIN_FIELD_NUMBER: _ClassVar[int]
    instagram: str
    facebook: str
    twitter: str
    youtube: str
    tiktok: str
    linkedin: str
    def __init__(self, instagram: _Optional[str] = ..., facebook: _Optional[str] = ..., twitter: _Optional[str] = ..., youtube: _Optional[str] = ..., tiktok: _Optional[str] = ..., linkedin: _Optional[str] = ...) -> None: ...

class ThemeConfig(_message.Message):
    __slots__ = ("preset", "colors", "typography", "custom_css", "header_style", "footer_style", "card_style", "button_style")
    PRESET_FIELD_NUMBER: _ClassVar[int]
    COLORS_FIELD_NUMBER: _ClassVar[int]
    TYPOGRAPHY_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_CSS_FIELD_NUMBER: _ClassVar[int]
    HEADER_STYLE_FIELD_NUMBER: _ClassVar[int]
    FOOTER_STYLE_FIELD_NUMBER: _ClassVar[int]
    CARD_STYLE_FIELD_NUMBER: _ClassVar[int]
    BUTTON_STYLE_FIELD_NUMBER: _ClassVar[int]
    preset: str
    colors: Colors
    typography: Typography
    custom_css: str
    header_style: str
    footer_style: str
    card_style: str
    button_style: str
    def __init__(self, preset: _Optional[str] = ..., colors: _Optional[_Union[Colors, _Mapping]] = ..., typography: _Optional[_Union[Typography, _Mapping]] = ..., custom_css: _Optional[str] = ..., header_style: _Optional[str] = ..., footer_style: _Optional[str] = ..., card_style: _Optional[str] = ..., button_style: _Optional[str] = ...) -> None: ...

class Colors(_message.Message):
    __slots__ = ("primary", "secondary", "accent", "background", "text", "success", "warning", "error", "promotion", "featured", "new_item")
    PRIMARY_FIELD_NUMBER: _ClassVar[int]
    SECONDARY_FIELD_NUMBER: _ClassVar[int]
    ACCENT_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    WARNING_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    PROMOTION_FIELD_NUMBER: _ClassVar[int]
    FEATURED_FIELD_NUMBER: _ClassVar[int]
    NEW_ITEM_FIELD_NUMBER: _ClassVar[int]
    primary: str
    secondary: str
    accent: str
    background: str
    text: str
    success: str
    warning: str
    error: str
    promotion: str
    featured: str
    new_item: str
    def __init__(self, primary: _Optional[str] = ..., secondary: _Optional[str] = ..., accent: _Optional[str] = ..., background: _Optional[str] = ..., text: _Optional[str] = ..., success: _Optional[str] = ..., warning: _Optional[str] = ..., error: _Optional[str] = ..., promotion: _Optional[str] = ..., featured: _Optional[str] = ..., new_item: _Optional[str] = ...) -> None: ...

class Typography(_message.Message):
    __slots__ = ("font_family", "heading_font", "base_size")
    FONT_FAMILY_FIELD_NUMBER: _ClassVar[int]
    HEADING_FONT_FIELD_NUMBER: _ClassVar[int]
    BASE_SIZE_FIELD_NUMBER: _ClassVar[int]
    font_family: str
    heading_font: str
    base_size: str
    def __init__(self, font_family: _Optional[str] = ..., heading_font: _Optional[str] = ..., base_size: _Optional[str] = ...) -> None: ...

class StoreSchedule(_message.Message):
    __slots__ = ("use_schedule", "timezone", "days", "special_dates", "closed_message", "allow_orders_when_closed")
    USE_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_DATES_FIELD_NUMBER: _ClassVar[int]
    CLOSED_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_ORDERS_WHEN_CLOSED_FIELD_NUMBER: _ClassVar[int]
    use_schedule: bool
    timezone: str
    days: _containers.RepeatedCompositeFieldContainer[DaySchedule]
    special_dates: _containers.RepeatedCompositeFieldContainer[SpecialDate]
    closed_message: str
    allow_orders_when_closed: bool
    def __init__(self, use_schedule: _Optional[bool] = ..., timezone: _Optional[str] = ..., days: _Optional[_Iterable[_Union[DaySchedule, _Mapping]]] = ..., special_dates: _Optional[_Iterable[_Union[SpecialDate, _Mapping]]] = ..., closed_message: _Optional[str] = ..., allow_orders_when_closed: _Optional[bool] = ...) -> None: ...

class DaySchedule(_message.Message):
    __slots__ = ("day_of_week", "is_open", "time_slots")
    DAY_OF_WEEK_FIELD_NUMBER: _ClassVar[int]
    IS_OPEN_FIELD_NUMBER: _ClassVar[int]
    TIME_SLOTS_FIELD_NUMBER: _ClassVar[int]
    day_of_week: int
    is_open: bool
    time_slots: _containers.RepeatedCompositeFieldContainer[TimeSlot]
    def __init__(self, day_of_week: _Optional[int] = ..., is_open: _Optional[bool] = ..., time_slots: _Optional[_Iterable[_Union[TimeSlot, _Mapping]]] = ...) -> None: ...

class TimeSlot(_message.Message):
    __slots__ = ("open_time", "close_time")
    OPEN_TIME_FIELD_NUMBER: _ClassVar[int]
    CLOSE_TIME_FIELD_NUMBER: _ClassVar[int]
    open_time: str
    close_time: str
    def __init__(self, open_time: _Optional[str] = ..., close_time: _Optional[str] = ...) -> None: ...

class SpecialDate(_message.Message):
    __slots__ = ("date", "is_closed", "description", "time_slots")
    DATE_FIELD_NUMBER: _ClassVar[int]
    IS_CLOSED_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TIME_SLOTS_FIELD_NUMBER: _ClassVar[int]
    date: str
    is_closed: bool
    description: str
    time_slots: _containers.RepeatedCompositeFieldContainer[TimeSlot]
    def __init__(self, date: _Optional[str] = ..., is_closed: _Optional[bool] = ..., description: _Optional[str] = ..., time_slots: _Optional[_Iterable[_Union[TimeSlot, _Mapping]]] = ...) -> None: ...

class DeliveryConfig(_message.Message):
    __slots__ = ("delivery_type", "calculation_type", "fixed_value", "free_shipping_above", "min_order_value", "default_estimated_days", "pickup_address", "pickup_instructions", "zones", "correios", "show_shipping_calculator", "delivery_enabled")
    DELIVERY_TYPE_FIELD_NUMBER: _ClassVar[int]
    CALCULATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    FIXED_VALUE_FIELD_NUMBER: _ClassVar[int]
    FREE_SHIPPING_ABOVE_FIELD_NUMBER: _ClassVar[int]
    MIN_ORDER_VALUE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_ESTIMATED_DAYS_FIELD_NUMBER: _ClassVar[int]
    PICKUP_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PICKUP_INSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    ZONES_FIELD_NUMBER: _ClassVar[int]
    CORREIOS_FIELD_NUMBER: _ClassVar[int]
    SHOW_SHIPPING_CALCULATOR_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_ENABLED_FIELD_NUMBER: _ClassVar[int]
    delivery_type: DeliveryType
    calculation_type: ShippingCalculationType
    fixed_value: float
    free_shipping_above: float
    min_order_value: float
    default_estimated_days: int
    pickup_address: str
    pickup_instructions: str
    zones: _containers.RepeatedCompositeFieldContainer[DeliveryZone]
    correios: CorreiosConfig
    show_shipping_calculator: bool
    delivery_enabled: bool
    def __init__(self, delivery_type: _Optional[_Union[DeliveryType, str]] = ..., calculation_type: _Optional[_Union[ShippingCalculationType, str]] = ..., fixed_value: _Optional[float] = ..., free_shipping_above: _Optional[float] = ..., min_order_value: _Optional[float] = ..., default_estimated_days: _Optional[int] = ..., pickup_address: _Optional[str] = ..., pickup_instructions: _Optional[str] = ..., zones: _Optional[_Iterable[_Union[DeliveryZone, _Mapping]]] = ..., correios: _Optional[_Union[CorreiosConfig, _Mapping]] = ..., show_shipping_calculator: _Optional[bool] = ..., delivery_enabled: _Optional[bool] = ...) -> None: ...

class DeliveryZone(_message.Message):
    __slots__ = ("id", "name", "cep_ranges", "neighborhoods", "cities", "states", "delivery_fee", "min_order_value", "estimated_days", "is_active")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CEP_RANGES_FIELD_NUMBER: _ClassVar[int]
    NEIGHBORHOODS_FIELD_NUMBER: _ClassVar[int]
    CITIES_FIELD_NUMBER: _ClassVar[int]
    STATES_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FEE_FIELD_NUMBER: _ClassVar[int]
    MIN_ORDER_VALUE_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_DAYS_FIELD_NUMBER: _ClassVar[int]
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    cep_ranges: _containers.RepeatedScalarFieldContainer[str]
    neighborhoods: _containers.RepeatedScalarFieldContainer[str]
    cities: _containers.RepeatedScalarFieldContainer[str]
    states: _containers.RepeatedScalarFieldContainer[str]
    delivery_fee: float
    min_order_value: float
    estimated_days: int
    is_active: bool
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., cep_ranges: _Optional[_Iterable[str]] = ..., neighborhoods: _Optional[_Iterable[str]] = ..., cities: _Optional[_Iterable[str]] = ..., states: _Optional[_Iterable[str]] = ..., delivery_fee: _Optional[float] = ..., min_order_value: _Optional[float] = ..., estimated_days: _Optional[int] = ..., is_active: _Optional[bool] = ...) -> None: ...

class CorreiosConfig(_message.Message):
    __slots__ = ("enabled", "cep_origem", "servicos", "usuario", "senha", "codigo_empresa")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    CEP_ORIGEM_FIELD_NUMBER: _ClassVar[int]
    SERVICOS_FIELD_NUMBER: _ClassVar[int]
    USUARIO_FIELD_NUMBER: _ClassVar[int]
    SENHA_FIELD_NUMBER: _ClassVar[int]
    CODIGO_EMPRESA_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    cep_origem: str
    servicos: _containers.RepeatedScalarFieldContainer[str]
    usuario: str
    senha: str
    codigo_empresa: str
    def __init__(self, enabled: _Optional[bool] = ..., cep_origem: _Optional[str] = ..., servicos: _Optional[_Iterable[str]] = ..., usuario: _Optional[str] = ..., senha: _Optional[str] = ..., codigo_empresa: _Optional[str] = ...) -> None: ...

class SEOConfig(_message.Message):
    __slots__ = ("meta_title", "meta_description", "meta_keywords", "og_image_url", "canonical_url", "enable_sitemap")
    META_TITLE_FIELD_NUMBER: _ClassVar[int]
    META_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    META_KEYWORDS_FIELD_NUMBER: _ClassVar[int]
    OG_IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    CANONICAL_URL_FIELD_NUMBER: _ClassVar[int]
    ENABLE_SITEMAP_FIELD_NUMBER: _ClassVar[int]
    meta_title: str
    meta_description: str
    meta_keywords: str
    og_image_url: str
    canonical_url: str
    enable_sitemap: bool
    def __init__(self, meta_title: _Optional[str] = ..., meta_description: _Optional[str] = ..., meta_keywords: _Optional[str] = ..., og_image_url: _Optional[str] = ..., canonical_url: _Optional[str] = ..., enable_sitemap: _Optional[bool] = ...) -> None: ...

class Banner(_message.Message):
    __slots__ = ("id", "title", "subtitle", "image_url", "image_url_mobile", "link_url", "link_target", "order", "is_active", "start_date", "end_date")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SUBTITLE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_MOBILE_FIELD_NUMBER: _ClassVar[int]
    LINK_URL_FIELD_NUMBER: _ClassVar[int]
    LINK_TARGET_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    subtitle: str
    image_url: str
    image_url_mobile: str
    link_url: str
    link_target: str
    order: int
    is_active: bool
    start_date: _timestamp_pb2.Timestamp
    end_date: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., subtitle: _Optional[str] = ..., image_url: _Optional[str] = ..., image_url_mobile: _Optional[str] = ..., link_url: _Optional[str] = ..., link_target: _Optional[str] = ..., order: _Optional[int] = ..., is_active: _Optional[bool] = ..., start_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class FeaturedSection(_message.Message):
    __slots__ = ("id", "type", "title", "order", "is_active", "config")
    class ConfigEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    id: str
    type: str
    title: str
    order: int
    is_active: bool
    config: _containers.ScalarMap[str, str]
    def __init__(self, id: _Optional[str] = ..., type: _Optional[str] = ..., title: _Optional[str] = ..., order: _Optional[int] = ..., is_active: _Optional[bool] = ..., config: _Optional[_Mapping[str, str]] = ...) -> None: ...

class CheckoutConfig(_message.Message):
    __slots__ = ("require_login", "allow_guest_checkout", "require_cpf", "require_phone", "require_address", "terms_url", "privacy_policy_url", "min_order_value")
    REQUIRE_LOGIN_FIELD_NUMBER: _ClassVar[int]
    ALLOW_GUEST_CHECKOUT_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_CPF_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_PHONE_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    TERMS_URL_FIELD_NUMBER: _ClassVar[int]
    PRIVACY_POLICY_URL_FIELD_NUMBER: _ClassVar[int]
    MIN_ORDER_VALUE_FIELD_NUMBER: _ClassVar[int]
    require_login: bool
    allow_guest_checkout: bool
    require_cpf: bool
    require_phone: bool
    require_address: bool
    terms_url: str
    privacy_policy_url: str
    min_order_value: float
    def __init__(self, require_login: _Optional[bool] = ..., allow_guest_checkout: _Optional[bool] = ..., require_cpf: _Optional[bool] = ..., require_phone: _Optional[bool] = ..., require_address: _Optional[bool] = ..., terms_url: _Optional[str] = ..., privacy_policy_url: _Optional[str] = ..., min_order_value: _Optional[float] = ...) -> None: ...

class CustomLayout(_message.Message):
    __slots__ = ("index", "cart", "productDetail", "productList")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    CART_FIELD_NUMBER: _ClassVar[int]
    PRODUCTDETAIL_FIELD_NUMBER: _ClassVar[int]
    PRODUCTLIST_FIELD_NUMBER: _ClassVar[int]
    index: str
    cart: str
    productDetail: str
    productList: str
    def __init__(self, index: _Optional[str] = ..., cart: _Optional[str] = ..., productDetail: _Optional[str] = ..., productList: _Optional[str] = ...) -> None: ...

class Wishlist(_message.Message):
    __slots__ = ("id", "customer_id", "customer_email", "items", "created_at", "updated_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    customer_id: str
    customer_email: str
    items: _containers.RepeatedCompositeFieldContainer[WishlistItem]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., customer_id: _Optional[str] = ..., customer_email: _Optional[str] = ..., items: _Optional[_Iterable[_Union[WishlistItem, _Mapping]]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class WishlistItem(_message.Message):
    __slots__ = ("product_id", "product_name", "product_slug", "product_image", "price_when_added", "current_price", "in_stock", "added_at")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_SLUG_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_IMAGE_FIELD_NUMBER: _ClassVar[int]
    PRICE_WHEN_ADDED_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PRICE_FIELD_NUMBER: _ClassVar[int]
    IN_STOCK_FIELD_NUMBER: _ClassVar[int]
    ADDED_AT_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    product_name: str
    product_slug: str
    product_image: str
    price_when_added: float
    current_price: float
    in_stock: bool
    added_at: _timestamp_pb2.Timestamp
    def __init__(self, product_id: _Optional[str] = ..., product_name: _Optional[str] = ..., product_slug: _Optional[str] = ..., product_image: _Optional[str] = ..., price_when_added: _Optional[float] = ..., current_price: _Optional[float] = ..., in_stock: _Optional[bool] = ..., added_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ProductReview(_message.Message):
    __slots__ = ("id", "product_id", "customer_id", "customer_name", "customer_email", "rating", "title", "comment", "verified_purchase", "approved", "created_at", "images", "reply")
    ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    RATING_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    VERIFIED_PURCHASE_FIELD_NUMBER: _ClassVar[int]
    APPROVED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    REPLY_FIELD_NUMBER: _ClassVar[int]
    id: str
    product_id: str
    customer_id: str
    customer_name: str
    customer_email: str
    rating: int
    title: str
    comment: str
    verified_purchase: bool
    approved: bool
    created_at: _timestamp_pb2.Timestamp
    images: _containers.RepeatedScalarFieldContainer[str]
    reply: ReviewReply
    def __init__(self, id: _Optional[str] = ..., product_id: _Optional[str] = ..., customer_id: _Optional[str] = ..., customer_name: _Optional[str] = ..., customer_email: _Optional[str] = ..., rating: _Optional[int] = ..., title: _Optional[str] = ..., comment: _Optional[str] = ..., verified_purchase: _Optional[bool] = ..., approved: _Optional[bool] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., images: _Optional[_Iterable[str]] = ..., reply: _Optional[_Union[ReviewReply, _Mapping]] = ...) -> None: ...

class ReviewReply(_message.Message):
    __slots__ = ("user_id", "user_name", "message", "replied_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    REPLIED_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    user_name: str
    message: str
    replied_at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., message: _Optional[str] = ..., replied_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ProductReviewSummary(_message.Message):
    __slots__ = ("product_id", "average_rating", "total_reviews", "rating_5_count", "rating_4_count", "rating_3_count", "rating_2_count", "rating_1_count")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    AVERAGE_RATING_FIELD_NUMBER: _ClassVar[int]
    TOTAL_REVIEWS_FIELD_NUMBER: _ClassVar[int]
    RATING_5_COUNT_FIELD_NUMBER: _ClassVar[int]
    RATING_4_COUNT_FIELD_NUMBER: _ClassVar[int]
    RATING_3_COUNT_FIELD_NUMBER: _ClassVar[int]
    RATING_2_COUNT_FIELD_NUMBER: _ClassVar[int]
    RATING_1_COUNT_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    average_rating: float
    total_reviews: int
    rating_5_count: int
    rating_4_count: int
    rating_3_count: int
    rating_2_count: int
    rating_1_count: int
    def __init__(self, product_id: _Optional[str] = ..., average_rating: _Optional[float] = ..., total_reviews: _Optional[int] = ..., rating_5_count: _Optional[int] = ..., rating_4_count: _Optional[int] = ..., rating_3_count: _Optional[int] = ..., rating_2_count: _Optional[int] = ..., rating_1_count: _Optional[int] = ...) -> None: ...

class StockNotification(_message.Message):
    __slots__ = ("id", "product_id", "product_name", "customer_email", "customer_phone", "notified", "created_at", "notified_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_PHONE_FIELD_NUMBER: _ClassVar[int]
    NOTIFIED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    NOTIFIED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    product_id: str
    product_name: str
    customer_email: str
    customer_phone: str
    notified: bool
    created_at: _timestamp_pb2.Timestamp
    notified_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., product_id: _Optional[str] = ..., product_name: _Optional[str] = ..., customer_email: _Optional[str] = ..., customer_phone: _Optional[str] = ..., notified: _Optional[bool] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., notified_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class StoreProduct(_message.Message):
    __slots__ = ("id", "name", "slug", "short_description", "description", "price", "original_price", "discount_percent", "category_id", "category_name", "brand_id", "brand_name", "images", "in_stock", "stock_quantity", "is_featured", "promotion_label", "unit", "variants", "highlights", "review_summary")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    SHORT_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    ORIGINAL_PRICE_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_PERCENT_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_NAME_FIELD_NUMBER: _ClassVar[int]
    BRAND_ID_FIELD_NUMBER: _ClassVar[int]
    BRAND_NAME_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    IN_STOCK_FIELD_NUMBER: _ClassVar[int]
    STOCK_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    IS_FEATURED_FIELD_NUMBER: _ClassVar[int]
    PROMOTION_LABEL_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    VARIANTS_FIELD_NUMBER: _ClassVar[int]
    HIGHLIGHTS_FIELD_NUMBER: _ClassVar[int]
    REVIEW_SUMMARY_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    slug: str
    short_description: str
    description: str
    price: float
    original_price: float
    discount_percent: float
    category_id: str
    category_name: str
    brand_id: str
    brand_name: str
    images: _containers.RepeatedCompositeFieldContainer[ProductImage]
    in_stock: bool
    stock_quantity: float
    is_featured: bool
    promotion_label: str
    unit: str
    variants: _containers.RepeatedCompositeFieldContainer[ProductVariant]
    highlights: _containers.RepeatedCompositeFieldContainer[ProductHighlight]
    review_summary: ProductReviewSummary
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., slug: _Optional[str] = ..., short_description: _Optional[str] = ..., description: _Optional[str] = ..., price: _Optional[float] = ..., original_price: _Optional[float] = ..., discount_percent: _Optional[float] = ..., category_id: _Optional[str] = ..., category_name: _Optional[str] = ..., brand_id: _Optional[str] = ..., brand_name: _Optional[str] = ..., images: _Optional[_Iterable[_Union[ProductImage, _Mapping]]] = ..., in_stock: _Optional[bool] = ..., stock_quantity: _Optional[float] = ..., is_featured: _Optional[bool] = ..., promotion_label: _Optional[str] = ..., unit: _Optional[str] = ..., variants: _Optional[_Iterable[_Union[ProductVariant, _Mapping]]] = ..., highlights: _Optional[_Iterable[_Union[ProductHighlight, _Mapping]]] = ..., review_summary: _Optional[_Union[ProductReviewSummary, _Mapping]] = ...) -> None: ...

class ProductImage(_message.Message):
    __slots__ = ("id", "url", "alt", "is_main", "order")
    ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    ALT_FIELD_NUMBER: _ClassVar[int]
    IS_MAIN_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    id: str
    url: str
    alt: str
    is_main: bool
    order: int
    def __init__(self, id: _Optional[str] = ..., url: _Optional[str] = ..., alt: _Optional[str] = ..., is_main: _Optional[bool] = ..., order: _Optional[int] = ...) -> None: ...

class ProductVariant(_message.Message):
    __slots__ = ("id", "sku", "color", "size", "price", "stock")
    ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    STOCK_FIELD_NUMBER: _ClassVar[int]
    id: str
    sku: str
    color: str
    size: str
    price: float
    stock: float
    def __init__(self, id: _Optional[str] = ..., sku: _Optional[str] = ..., color: _Optional[str] = ..., size: _Optional[str] = ..., price: _Optional[float] = ..., stock: _Optional[float] = ...) -> None: ...

class ProductHighlight(_message.Message):
    __slots__ = ("icon", "title", "description")
    ICON_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    icon: str
    title: str
    description: str
    def __init__(self, icon: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class StoreService(_message.Message):
    __slots__ = ("id", "name", "slug", "short_description", "description", "price", "unit", "is_available", "is_featured", "image_url", "duration_minutes", "requires_scheduling")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    SHORT_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    IS_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    IS_FEATURED_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    DURATION_MINUTES_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_SCHEDULING_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    slug: str
    short_description: str
    description: str
    price: float
    unit: str
    is_available: bool
    is_featured: bool
    image_url: str
    duration_minutes: int
    requires_scheduling: bool
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., slug: _Optional[str] = ..., short_description: _Optional[str] = ..., description: _Optional[str] = ..., price: _Optional[float] = ..., unit: _Optional[str] = ..., is_available: _Optional[bool] = ..., is_featured: _Optional[bool] = ..., image_url: _Optional[str] = ..., duration_minutes: _Optional[int] = ..., requires_scheduling: _Optional[bool] = ...) -> None: ...

class StoreCategory(_message.Message):
    __slots__ = ("id", "name", "slug", "image_url", "product_count", "parent_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_COUNT_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    slug: str
    image_url: str
    product_count: int
    parent_id: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., slug: _Optional[str] = ..., image_url: _Optional[str] = ..., product_count: _Optional[int] = ..., parent_id: _Optional[str] = ...) -> None: ...

class StoreBrand(_message.Message):
    __slots__ = ("id", "name", "slug", "logo_url", "product_count")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    LOGO_URL_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_COUNT_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    slug: str
    logo_url: str
    product_count: int
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., slug: _Optional[str] = ..., logo_url: _Optional[str] = ..., product_count: _Optional[int] = ...) -> None: ...

class ShippingOption(_message.Message):
    __slots__ = ("id", "name", "description", "price", "estimated_days", "carrier", "service_code")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_DAYS_FIELD_NUMBER: _ClassVar[int]
    CARRIER_FIELD_NUMBER: _ClassVar[int]
    SERVICE_CODE_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    description: str
    price: float
    estimated_days: int
    carrier: str
    service_code: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., price: _Optional[float] = ..., estimated_days: _Optional[int] = ..., carrier: _Optional[str] = ..., service_code: _Optional[str] = ...) -> None: ...

class CreateEcommerceRequest(_message.Message):
    __slots__ = ("ecommerce",)
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    ecommerce: Ecommerce
    def __init__(self, ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ...) -> None: ...

class CreateEcommerceResponse(_message.Message):
    __slots__ = ("ecommerce",)
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    ecommerce: Ecommerce
    def __init__(self, ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ...) -> None: ...

class UpdateEcommerceRequest(_message.Message):
    __slots__ = ("id", "ecommerce", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    ecommerce: Ecommerce
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateEcommerceResponse(_message.Message):
    __slots__ = ("ecommerce",)
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    ecommerce: Ecommerce
    def __init__(self, ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ...) -> None: ...

class DeleteEcommerceRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteEcommerceResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEcommerceRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEcommerceResponse(_message.Message):
    __slots__ = ("ecommerce",)
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    ecommerce: Ecommerce
    def __init__(self, ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ...) -> None: ...

class ListEcommerceRequest(_message.Message):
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

class ListEcommerceResponse(_message.Message):
    __slots__ = ("ecommerceList", "next_page_token")
    ECOMMERCELIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    ecommerceList: _containers.RepeatedCompositeFieldContainer[Ecommerce]
    next_page_token: str
    def __init__(self, ecommerceList: _Optional[_Iterable[_Union[Ecommerce, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class CloneEcommerceRequest(_message.Message):
    __slots__ = ("id", "target_slug")
    ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_SLUG_FIELD_NUMBER: _ClassVar[int]
    id: str
    target_slug: str
    def __init__(self, id: _Optional[str] = ..., target_slug: _Optional[str] = ...) -> None: ...

class CloneEcommerceResponse(_message.Message):
    __slots__ = ("ecommerce",)
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    ecommerce: Ecommerce
    def __init__(self, ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ...) -> None: ...

class ExportEcommerceRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ExportEcommerceResponse(_message.Message):
    __slots__ = ("ecommerce",)
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    ecommerce: Ecommerce
    def __init__(self, ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ...) -> None: ...

class ImportEcommerceRequest(_message.Message):
    __slots__ = ("ecommerce", "mode", "target_slug", "target_id")
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    TARGET_SLUG_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    ecommerce: Ecommerce
    mode: ImportMode
    target_slug: str
    target_id: str
    def __init__(self, ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ..., mode: _Optional[_Union[ImportMode, str]] = ..., target_slug: _Optional[str] = ..., target_id: _Optional[str] = ...) -> None: ...

class ImportEcommerceResponse(_message.Message):
    __slots__ = ("ecommerce",)
    ECOMMERCE_FIELD_NUMBER: _ClassVar[int]
    ecommerce: Ecommerce
    def __init__(self, ecommerce: _Optional[_Union[Ecommerce, _Mapping]] = ...) -> None: ...

class GetStoreConfigRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class GetStoreConfigResponse(_message.Message):
    __slots__ = ("config", "is_open", "next_open_time", "closed_message")
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    IS_OPEN_FIELD_NUMBER: _ClassVar[int]
    NEXT_OPEN_TIME_FIELD_NUMBER: _ClassVar[int]
    CLOSED_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    config: Ecommerce
    is_open: bool
    next_open_time: str
    closed_message: str
    def __init__(self, config: _Optional[_Union[Ecommerce, _Mapping]] = ..., is_open: _Optional[bool] = ..., next_open_time: _Optional[str] = ..., closed_message: _Optional[str] = ...) -> None: ...

class ListStoreProductsRequest(_message.Message):
    __slots__ = ("org_id", "category_id", "brand_id", "search", "price_min", "price_max", "only_featured", "only_promotion", "only_in_stock", "sort_by", "sort_order", "page", "page_size")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_ID_FIELD_NUMBER: _ClassVar[int]
    BRAND_ID_FIELD_NUMBER: _ClassVar[int]
    SEARCH_FIELD_NUMBER: _ClassVar[int]
    PRICE_MIN_FIELD_NUMBER: _ClassVar[int]
    PRICE_MAX_FIELD_NUMBER: _ClassVar[int]
    ONLY_FEATURED_FIELD_NUMBER: _ClassVar[int]
    ONLY_PROMOTION_FIELD_NUMBER: _ClassVar[int]
    ONLY_IN_STOCK_FIELD_NUMBER: _ClassVar[int]
    SORT_BY_FIELD_NUMBER: _ClassVar[int]
    SORT_ORDER_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    category_id: str
    brand_id: str
    search: str
    price_min: float
    price_max: float
    only_featured: bool
    only_promotion: bool
    only_in_stock: bool
    sort_by: str
    sort_order: str
    page: int
    page_size: int
    def __init__(self, org_id: _Optional[str] = ..., category_id: _Optional[str] = ..., brand_id: _Optional[str] = ..., search: _Optional[str] = ..., price_min: _Optional[float] = ..., price_max: _Optional[float] = ..., only_featured: _Optional[bool] = ..., only_promotion: _Optional[bool] = ..., only_in_stock: _Optional[bool] = ..., sort_by: _Optional[str] = ..., sort_order: _Optional[str] = ..., page: _Optional[int] = ..., page_size: _Optional[int] = ...) -> None: ...

class ListStoreProductsResponse(_message.Message):
    __slots__ = ("products", "total", "page", "total_pages")
    PRODUCTS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PAGES_FIELD_NUMBER: _ClassVar[int]
    products: _containers.RepeatedCompositeFieldContainer[StoreProduct]
    total: int
    page: int
    total_pages: int
    def __init__(self, products: _Optional[_Iterable[_Union[StoreProduct, _Mapping]]] = ..., total: _Optional[int] = ..., page: _Optional[int] = ..., total_pages: _Optional[int] = ...) -> None: ...

class GetStoreProductRequest(_message.Message):
    __slots__ = ("org_id", "slug")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    slug: str
    def __init__(self, org_id: _Optional[str] = ..., slug: _Optional[str] = ...) -> None: ...

class GetStoreProductResponse(_message.Message):
    __slots__ = ("product", "related_products")
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    RELATED_PRODUCTS_FIELD_NUMBER: _ClassVar[int]
    product: StoreProduct
    related_products: _containers.RepeatedCompositeFieldContainer[StoreProduct]
    def __init__(self, product: _Optional[_Union[StoreProduct, _Mapping]] = ..., related_products: _Optional[_Iterable[_Union[StoreProduct, _Mapping]]] = ...) -> None: ...

class ListStoreServicesRequest(_message.Message):
    __slots__ = ("org_id", "search", "only_featured", "page", "page_size")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SEARCH_FIELD_NUMBER: _ClassVar[int]
    ONLY_FEATURED_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    search: str
    only_featured: bool
    page: int
    page_size: int
    def __init__(self, org_id: _Optional[str] = ..., search: _Optional[str] = ..., only_featured: _Optional[bool] = ..., page: _Optional[int] = ..., page_size: _Optional[int] = ...) -> None: ...

class ListStoreServicesResponse(_message.Message):
    __slots__ = ("services", "total", "page", "total_pages")
    SERVICES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PAGES_FIELD_NUMBER: _ClassVar[int]
    services: _containers.RepeatedCompositeFieldContainer[StoreService]
    total: int
    page: int
    total_pages: int
    def __init__(self, services: _Optional[_Iterable[_Union[StoreService, _Mapping]]] = ..., total: _Optional[int] = ..., page: _Optional[int] = ..., total_pages: _Optional[int] = ...) -> None: ...

class GetStoreServiceRequest(_message.Message):
    __slots__ = ("org_id", "slug")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    slug: str
    def __init__(self, org_id: _Optional[str] = ..., slug: _Optional[str] = ...) -> None: ...

class GetStoreServiceResponse(_message.Message):
    __slots__ = ("service",)
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    service: StoreService
    def __init__(self, service: _Optional[_Union[StoreService, _Mapping]] = ...) -> None: ...

class ListStoreCategoriesRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class ListStoreCategoriesResponse(_message.Message):
    __slots__ = ("categories",)
    CATEGORIES_FIELD_NUMBER: _ClassVar[int]
    categories: _containers.RepeatedCompositeFieldContainer[StoreCategory]
    def __init__(self, categories: _Optional[_Iterable[_Union[StoreCategory, _Mapping]]] = ...) -> None: ...

class ListStoreBrandsRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class ListStoreBrandsResponse(_message.Message):
    __slots__ = ("brands",)
    BRANDS_FIELD_NUMBER: _ClassVar[int]
    brands: _containers.RepeatedCompositeFieldContainer[StoreBrand]
    def __init__(self, brands: _Optional[_Iterable[_Union[StoreBrand, _Mapping]]] = ...) -> None: ...

class CalculateShippingRequest(_message.Message):
    __slots__ = ("org_id", "destination_cep", "items", "order_value")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_CEP_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    ORDER_VALUE_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    destination_cep: str
    items: _containers.RepeatedCompositeFieldContainer[ShippingItem]
    order_value: float
    def __init__(self, org_id: _Optional[str] = ..., destination_cep: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ShippingItem, _Mapping]]] = ..., order_value: _Optional[float] = ...) -> None: ...

class ShippingItem(_message.Message):
    __slots__ = ("product_id", "quantity", "weight", "height", "width", "length")
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    product_id: str
    quantity: float
    weight: float
    height: float
    width: float
    length: float
    def __init__(self, product_id: _Optional[str] = ..., quantity: _Optional[float] = ..., weight: _Optional[float] = ..., height: _Optional[float] = ..., width: _Optional[float] = ..., length: _Optional[float] = ...) -> None: ...

class CalculateShippingResponse(_message.Message):
    __slots__ = ("options", "error")
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    options: _containers.RepeatedCompositeFieldContainer[ShippingOption]
    error: str
    def __init__(self, options: _Optional[_Iterable[_Union[ShippingOption, _Mapping]]] = ..., error: _Optional[str] = ...) -> None: ...

class ValidateCouponRequest(_message.Message):
    __slots__ = ("org_id", "coupon_code", "order_value", "product_ids")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    COUPON_CODE_FIELD_NUMBER: _ClassVar[int]
    ORDER_VALUE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_IDS_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    coupon_code: str
    order_value: float
    product_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, org_id: _Optional[str] = ..., coupon_code: _Optional[str] = ..., order_value: _Optional[float] = ..., product_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ValidateCouponResponse(_message.Message):
    __slots__ = ("valid", "message", "discount_value", "discount_percent", "coupon_id", "coupon_name")
    VALID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_VALUE_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_PERCENT_FIELD_NUMBER: _ClassVar[int]
    COUPON_ID_FIELD_NUMBER: _ClassVar[int]
    COUPON_NAME_FIELD_NUMBER: _ClassVar[int]
    valid: bool
    message: str
    discount_value: float
    discount_percent: float
    coupon_id: str
    coupon_name: str
    def __init__(self, valid: _Optional[bool] = ..., message: _Optional[str] = ..., discount_value: _Optional[float] = ..., discount_percent: _Optional[float] = ..., coupon_id: _Optional[str] = ..., coupon_name: _Optional[str] = ...) -> None: ...

class GetCartRequest(_message.Message):
    __slots__ = ("org_id", "cart_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    CART_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    cart_id: str
    def __init__(self, org_id: _Optional[str] = ..., cart_id: _Optional[str] = ...) -> None: ...

class PrepareCheckoutRequest(_message.Message):
    __slots__ = ("org_id", "items", "cpf_cnpj", "callback_url", "external_reference", "callback_secret", "metadata")
    class MetadataEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    CALLBACK_URL_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_REFERENCE_FIELD_NUMBER: _ClassVar[int]
    CALLBACK_SECRET_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    items: _containers.RepeatedCompositeFieldContainer[PrepareCheckoutItem]
    cpf_cnpj: str
    callback_url: str
    external_reference: str
    callback_secret: str
    metadata: _containers.ScalarMap[str, str]
    def __init__(self, org_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[PrepareCheckoutItem, _Mapping]]] = ..., cpf_cnpj: _Optional[str] = ..., callback_url: _Optional[str] = ..., external_reference: _Optional[str] = ..., callback_secret: _Optional[str] = ..., metadata: _Optional[_Mapping[str, str]] = ...) -> None: ...

class PrepareCheckoutItem(_message.Message):
    __slots__ = ("product_code", "product_id", "quantity", "service_code", "service_id")
    PRODUCT_CODE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    SERVICE_CODE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    product_code: str
    product_id: str
    quantity: float
    service_code: str
    service_id: str
    def __init__(self, product_code: _Optional[str] = ..., product_id: _Optional[str] = ..., quantity: _Optional[float] = ..., service_code: _Optional[str] = ..., service_id: _Optional[str] = ...) -> None: ...

class PrepareCheckoutResponse(_message.Message):
    __slots__ = ("pedido_id", "pedido_numero", "reused")
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    REUSED_FIELD_NUMBER: _ClassVar[int]
    pedido_id: str
    pedido_numero: int
    reused: bool
    def __init__(self, pedido_id: _Optional[str] = ..., pedido_numero: _Optional[int] = ..., reused: _Optional[bool] = ...) -> None: ...

class GetCartResponse(_message.Message):
    __slots__ = ("cart_id", "items", "subtotal", "discount", "shipping", "total", "coupon_code")
    CART_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    COUPON_CODE_FIELD_NUMBER: _ClassVar[int]
    cart_id: str
    items: _containers.RepeatedCompositeFieldContainer[CartItem]
    subtotal: float
    discount: float
    shipping: float
    total: float
    coupon_code: str
    def __init__(self, cart_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[CartItem, _Mapping]]] = ..., subtotal: _Optional[float] = ..., discount: _Optional[float] = ..., shipping: _Optional[float] = ..., total: _Optional[float] = ..., coupon_code: _Optional[str] = ...) -> None: ...

class CartItem(_message.Message):
    __slots__ = ("id", "product_id", "service_id", "name", "image_url", "quantity", "unit_price", "total_price", "variant_id", "variant_label")
    ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    UNIT_PRICE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PRICE_FIELD_NUMBER: _ClassVar[int]
    VARIANT_ID_FIELD_NUMBER: _ClassVar[int]
    VARIANT_LABEL_FIELD_NUMBER: _ClassVar[int]
    id: str
    product_id: str
    service_id: str
    name: str
    image_url: str
    quantity: float
    unit_price: float
    total_price: float
    variant_id: str
    variant_label: str
    def __init__(self, id: _Optional[str] = ..., product_id: _Optional[str] = ..., service_id: _Optional[str] = ..., name: _Optional[str] = ..., image_url: _Optional[str] = ..., quantity: _Optional[float] = ..., unit_price: _Optional[float] = ..., total_price: _Optional[float] = ..., variant_id: _Optional[str] = ..., variant_label: _Optional[str] = ...) -> None: ...

class AddToCartRequest(_message.Message):
    __slots__ = ("org_id", "cart_id", "product_id", "service_id", "quantity", "variant_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    CART_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    VARIANT_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    cart_id: str
    product_id: str
    service_id: str
    quantity: float
    variant_id: str
    def __init__(self, org_id: _Optional[str] = ..., cart_id: _Optional[str] = ..., product_id: _Optional[str] = ..., service_id: _Optional[str] = ..., quantity: _Optional[float] = ..., variant_id: _Optional[str] = ...) -> None: ...

class AddToCartResponse(_message.Message):
    __slots__ = ("cart_id", "items", "subtotal", "total")
    CART_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    cart_id: str
    items: _containers.RepeatedCompositeFieldContainer[CartItem]
    subtotal: float
    total: float
    def __init__(self, cart_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[CartItem, _Mapping]]] = ..., subtotal: _Optional[float] = ..., total: _Optional[float] = ...) -> None: ...

class RemoveFromCartRequest(_message.Message):
    __slots__ = ("org_id", "cart_id", "item_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    CART_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    cart_id: str
    item_id: str
    def __init__(self, org_id: _Optional[str] = ..., cart_id: _Optional[str] = ..., item_id: _Optional[str] = ...) -> None: ...

class RemoveFromCartResponse(_message.Message):
    __slots__ = ("cart_id", "items", "subtotal", "total")
    CART_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    cart_id: str
    items: _containers.RepeatedCompositeFieldContainer[CartItem]
    subtotal: float
    total: float
    def __init__(self, cart_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[CartItem, _Mapping]]] = ..., subtotal: _Optional[float] = ..., total: _Optional[float] = ...) -> None: ...

class GetWishlistRequest(_message.Message):
    __slots__ = ("org_id", "customer_email", "wishlist_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    WISHLIST_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    customer_email: str
    wishlist_id: str
    def __init__(self, org_id: _Optional[str] = ..., customer_email: _Optional[str] = ..., wishlist_id: _Optional[str] = ...) -> None: ...

class GetWishlistResponse(_message.Message):
    __slots__ = ("wishlist",)
    WISHLIST_FIELD_NUMBER: _ClassVar[int]
    wishlist: Wishlist
    def __init__(self, wishlist: _Optional[_Union[Wishlist, _Mapping]] = ...) -> None: ...

class RemoveFromWishlistRequest(_message.Message):
    __slots__ = ("org_id", "product_id", "customer_email", "wishlist_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    WISHLIST_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    product_id: str
    customer_email: str
    wishlist_id: str
    def __init__(self, org_id: _Optional[str] = ..., product_id: _Optional[str] = ..., customer_email: _Optional[str] = ..., wishlist_id: _Optional[str] = ...) -> None: ...

class RemoveFromWishlistResponse(_message.Message):
    __slots__ = ("wishlist",)
    WISHLIST_FIELD_NUMBER: _ClassVar[int]
    wishlist: Wishlist
    def __init__(self, wishlist: _Optional[_Union[Wishlist, _Mapping]] = ...) -> None: ...

class ListProductReviewsRequest(_message.Message):
    __slots__ = ("org_id", "product_id", "page", "page_size", "sort_by")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    SORT_BY_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    product_id: str
    page: int
    page_size: int
    sort_by: str
    def __init__(self, org_id: _Optional[str] = ..., product_id: _Optional[str] = ..., page: _Optional[int] = ..., page_size: _Optional[int] = ..., sort_by: _Optional[str] = ...) -> None: ...

class ListProductReviewsResponse(_message.Message):
    __slots__ = ("reviews", "total", "page", "total_pages")
    REVIEWS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PAGES_FIELD_NUMBER: _ClassVar[int]
    reviews: _containers.RepeatedCompositeFieldContainer[ProductReview]
    total: int
    page: int
    total_pages: int
    def __init__(self, reviews: _Optional[_Iterable[_Union[ProductReview, _Mapping]]] = ..., total: _Optional[int] = ..., page: _Optional[int] = ..., total_pages: _Optional[int] = ...) -> None: ...

class CreateProductReviewRequest(_message.Message):
    __slots__ = ("org_id", "product_id", "customer_name", "customer_email", "rating", "title", "comment", "images", "order_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    RATING_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    product_id: str
    customer_name: str
    customer_email: str
    rating: int
    title: str
    comment: str
    images: _containers.RepeatedScalarFieldContainer[str]
    order_id: str
    def __init__(self, org_id: _Optional[str] = ..., product_id: _Optional[str] = ..., customer_name: _Optional[str] = ..., customer_email: _Optional[str] = ..., rating: _Optional[int] = ..., title: _Optional[str] = ..., comment: _Optional[str] = ..., images: _Optional[_Iterable[str]] = ..., order_id: _Optional[str] = ...) -> None: ...

class CreateProductReviewResponse(_message.Message):
    __slots__ = ("review", "message")
    REVIEW_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    review: ProductReview
    message: str
    def __init__(self, review: _Optional[_Union[ProductReview, _Mapping]] = ..., message: _Optional[str] = ...) -> None: ...

class GetProductReviewSummaryRequest(_message.Message):
    __slots__ = ("org_id", "product_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    product_id: str
    def __init__(self, org_id: _Optional[str] = ..., product_id: _Optional[str] = ...) -> None: ...

class GetProductReviewSummaryResponse(_message.Message):
    __slots__ = ("summary",)
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    summary: ProductReviewSummary
    def __init__(self, summary: _Optional[_Union[ProductReviewSummary, _Mapping]] = ...) -> None: ...

class CreateStockNotificationRequest(_message.Message):
    __slots__ = ("org_id", "product_id", "customer_email", "customer_phone")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_PHONE_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    product_id: str
    customer_email: str
    customer_phone: str
    def __init__(self, org_id: _Optional[str] = ..., product_id: _Optional[str] = ..., customer_email: _Optional[str] = ..., customer_phone: _Optional[str] = ...) -> None: ...

class CreateStockNotificationResponse(_message.Message):
    __slots__ = ("notification", "message")
    NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    notification: StockNotification
    message: str
    def __init__(self, notification: _Optional[_Union[StockNotification, _Mapping]] = ..., message: _Optional[str] = ...) -> None: ...
