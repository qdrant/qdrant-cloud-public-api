import datetime

from buf.validate import validate_pb2 as _validate_pb2
from google.protobuf import descriptor_pb2 as _descriptor_pb2
from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from qdrant.cloud.common.v1 import common_pb2 as _common_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EventType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_TYPE_UNSPECIFIED: _ClassVar[EventType]
    EVENT_TYPE_CREATED: _ClassVar[EventType]
    EVENT_TYPE_UPDATED: _ClassVar[EventType]
    EVENT_TYPE_DELETED: _ClassVar[EventType]
    EVENT_TYPE_ACTION: _ClassVar[EventType]

class ResultStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RESULT_STATUS_UNSPECIFIED: _ClassVar[ResultStatus]
    RESULT_STATUS_SUCCESS: _ClassVar[ResultStatus]
    RESULT_STATUS_FAILURE: _ClassVar[ResultStatus]
    RESULT_STATUS_REJECTED: _ClassVar[ResultStatus]
    RESULT_STATUS_DENIED: _ClassVar[ResultStatus]

class ConfirmationStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONFIRMATION_STATUS_UNSPECIFIED: _ClassVar[ConfirmationStatus]
    CONFIRMATION_STATUS_CONFIRMED: _ClassVar[ConfirmationStatus]
    CONFIRMATION_STATUS_NOT_ASKED: _ClassVar[ConfirmationStatus]

class EventSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_SOURCE_UNSPECIFIED: _ClassVar[EventSource]
    EVENT_SOURCE_PUBLIC_API: _ClassVar[EventSource]
    EVENT_SOURCE_INTERNAL_API: _ClassVar[EventSource]
    EVENT_SOURCE_KUBERNETES: _ClassVar[EventSource]
EVENT_TYPE_UNSPECIFIED: EventType
EVENT_TYPE_CREATED: EventType
EVENT_TYPE_UPDATED: EventType
EVENT_TYPE_DELETED: EventType
EVENT_TYPE_ACTION: EventType
RESULT_STATUS_UNSPECIFIED: ResultStatus
RESULT_STATUS_SUCCESS: ResultStatus
RESULT_STATUS_FAILURE: ResultStatus
RESULT_STATUS_REJECTED: ResultStatus
RESULT_STATUS_DENIED: ResultStatus
CONFIRMATION_STATUS_UNSPECIFIED: ConfirmationStatus
CONFIRMATION_STATUS_CONFIRMED: ConfirmationStatus
CONFIRMATION_STATUS_NOT_ASKED: ConfirmationStatus
EVENT_SOURCE_UNSPECIFIED: EventSource
EVENT_SOURCE_PUBLIC_API: EventSource
EVENT_SOURCE_INTERNAL_API: EventSource
EVENT_SOURCE_KUBERNETES: EventSource
EVENT_OPTIONS_FIELD_NUMBER: _ClassVar[int]
event_options: _descriptor.FieldDescriptor

class EventOptions(_message.Message):
    __slots__ = ("event_type", "resource_type", "status_only", "resource_id_field", "resource_url_template", "action_type", "additional_context_fields", "additional_payload_fields")
    class AdditionalContextFieldsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    class AdditionalPayloadFieldsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    STATUS_ONLY_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_URL_TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    ACTION_TYPE_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_CONTEXT_FIELDS_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_PAYLOAD_FIELDS_FIELD_NUMBER: _ClassVar[int]
    event_type: EventType
    resource_type: str
    status_only: bool
    resource_id_field: str
    resource_url_template: str
    action_type: str
    additional_context_fields: _containers.ScalarMap[str, str]
    additional_payload_fields: _containers.ScalarMap[str, str]
    def __init__(self, event_type: _Optional[_Union[EventType, str]] = ..., resource_type: _Optional[str] = ..., status_only: _Optional[bool] = ..., resource_id_field: _Optional[str] = ..., resource_url_template: _Optional[str] = ..., action_type: _Optional[str] = ..., additional_context_fields: _Optional[_Mapping[str, str]] = ..., additional_payload_fields: _Optional[_Mapping[str, str]] = ...) -> None: ...

class Result(_message.Message):
    __slots__ = ("status", "status_code", "error_reason")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    STATUS_CODE_FIELD_NUMBER: _ClassVar[int]
    ERROR_REASON_FIELD_NUMBER: _ClassVar[int]
    status: ResultStatus
    status_code: int
    error_reason: str
    def __init__(self, status: _Optional[_Union[ResultStatus, str]] = ..., status_code: _Optional[int] = ..., error_reason: _Optional[str] = ...) -> None: ...

class Event(_message.Message):
    __slots__ = ("id", "created_at", "duration", "ip_address", "result", "caller", "via_global_grant", "confirmation_status", "account_id", "source_rpc", "source", "trace_id", "event_type", "resource_type", "status_only", "resource_id", "resource_url", "action_type", "additional_context", "additional_payload")
    class AdditionalContextEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    IP_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    CALLER_FIELD_NUMBER: _ClassVar[int]
    VIA_GLOBAL_GRANT_FIELD_NUMBER: _ClassVar[int]
    CONFIRMATION_STATUS_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_RPC_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TRACE_ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    STATUS_ONLY_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_URL_FIELD_NUMBER: _ClassVar[int]
    ACTION_TYPE_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_CONTEXT_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    duration: _duration_pb2.Duration
    ip_address: str
    result: Result
    caller: _common_pb2.Caller
    via_global_grant: bool
    confirmation_status: ConfirmationStatus
    account_id: str
    source_rpc: str
    source: EventSource
    trace_id: str
    event_type: EventType
    resource_type: str
    status_only: bool
    resource_id: str
    resource_url: str
    action_type: str
    additional_context: _containers.ScalarMap[str, str]
    additional_payload: _struct_pb2.Struct
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., duration: _Optional[_Union[datetime.timedelta, _duration_pb2.Duration, _Mapping]] = ..., ip_address: _Optional[str] = ..., result: _Optional[_Union[Result, _Mapping]] = ..., caller: _Optional[_Union[_common_pb2.Caller, _Mapping]] = ..., via_global_grant: _Optional[bool] = ..., confirmation_status: _Optional[_Union[ConfirmationStatus, str]] = ..., account_id: _Optional[str] = ..., source_rpc: _Optional[str] = ..., source: _Optional[_Union[EventSource, str]] = ..., trace_id: _Optional[str] = ..., event_type: _Optional[_Union[EventType, str]] = ..., resource_type: _Optional[str] = ..., status_only: _Optional[bool] = ..., resource_id: _Optional[str] = ..., resource_url: _Optional[str] = ..., action_type: _Optional[str] = ..., additional_context: _Optional[_Mapping[str, str]] = ..., additional_payload: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...
