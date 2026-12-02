from buf.validate import validate_pb2 as _validate_pb2
from google.api import annotations_pb2 as _annotations_pb2
from qdrant.cloud.common.v1 import common_pb2 as _common_pb2
from qdrant.cloud.facade.mcp.v1 import mcp_options_pb2 as _mcp_options_pb2
from qdrant.cloud.facade.v1 import facade_options_pb2 as _facade_options_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UsageType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    USAGE_TYPE_UNSPECIFIED: _ClassVar[UsageType]
    USAGE_TYPE_STORAGE: _ClassVar[UsageType]
    USAGE_TYPE_BACKUP: _ClassVar[UsageType]
    USAGE_TYPE_UPDATE_DATA: _ClassVar[UsageType]
    USAGE_TYPE_UPDATE_INDEXED_DATA: _ClassVar[UsageType]
    USAGE_TYPE_UPDATE_REQUESTS: _ClassVar[UsageType]
    USAGE_TYPE_SEARCH_COLD_READ: _ClassVar[UsageType]
    USAGE_TYPE_SEARCH_CACHED_READ: _ClassVar[UsageType]
    USAGE_TYPE_SEARCH_RESPONSE: _ClassVar[UsageType]

class PriceUnit(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PRICE_UNIT_UNSPECIFIED: _ClassVar[PriceUnit]
    PRICE_UNIT_GB_MONTH: _ClassVar[PriceUnit]
    PRICE_UNIT_GB: _ClassVar[PriceUnit]
    PRICE_UNIT_THOUSAND_REQUESTS: _ClassVar[PriceUnit]
USAGE_TYPE_UNSPECIFIED: UsageType
USAGE_TYPE_STORAGE: UsageType
USAGE_TYPE_BACKUP: UsageType
USAGE_TYPE_UPDATE_DATA: UsageType
USAGE_TYPE_UPDATE_INDEXED_DATA: UsageType
USAGE_TYPE_UPDATE_REQUESTS: UsageType
USAGE_TYPE_SEARCH_COLD_READ: UsageType
USAGE_TYPE_SEARCH_CACHED_READ: UsageType
USAGE_TYPE_SEARCH_RESPONSE: UsageType
PRICE_UNIT_UNSPECIFIED: PriceUnit
PRICE_UNIT_GB_MONTH: PriceUnit
PRICE_UNIT_GB: PriceUnit
PRICE_UNIT_THOUSAND_REQUESTS: PriceUnit

class ListServerlessPricesRequest(_message.Message):
    __slots__ = ("account_id",)
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    account_id: str
    def __init__(self, account_id: _Optional[str] = ...) -> None: ...

class ListServerlessPricesResponse(_message.Message):
    __slots__ = ("currency", "items")
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    currency: str
    items: _containers.RepeatedCompositeFieldContainer[ServerlessPrice]
    def __init__(self, currency: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ServerlessPrice, _Mapping]]] = ...) -> None: ...

class ListGlobalServerlessPricesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListGlobalServerlessPricesResponse(_message.Message):
    __slots__ = ("currency", "items")
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    currency: str
    items: _containers.RepeatedCompositeFieldContainer[ServerlessPrice]
    def __init__(self, currency: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ServerlessPrice, _Mapping]]] = ...) -> None: ...

class ServerlessPrice(_message.Message):
    __slots__ = ("usage_type", "unit", "original_price", "discounted_price", "discount_percentage")
    USAGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    ORIGINAL_PRICE_FIELD_NUMBER: _ClassVar[int]
    DISCOUNTED_PRICE_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    usage_type: UsageType
    unit: PriceUnit
    original_price: str
    discounted_price: str
    discount_percentage: float
    def __init__(self, usage_type: _Optional[_Union[UsageType, str]] = ..., unit: _Optional[_Union[PriceUnit, str]] = ..., original_price: _Optional[str] = ..., discounted_price: _Optional[str] = ..., discount_percentage: _Optional[float] = ...) -> None: ...
