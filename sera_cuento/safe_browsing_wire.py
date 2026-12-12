"""Bounded decoder for SearchUrlsResponse, ThreatUrl and protobuf Duration only.

The v5 REST service returns protobuf despite JSON examples in its reference.
No general message loading, code generation, recursion, or external dependency.
"""
import json

TYPES = {1: 'MALWARE', 2: 'SOCIAL_ENGINEERING', 3: 'UNWANTED_SOFTWARE',
         4: 'POTENTIALLY_HARMFUL_APPLICATION'}


def _varint(data, offset):
    value = 0
    for index in range(10):
        if offset >= len(data):
            raise ValueError('truncated_varint')
        byte = data[offset]
        offset += 1
        if index == 9 and byte > 1:
            raise ValueError('varint_overflow')
        value |= (byte & 127) << (7 * index)
        if byte < 128:
            return value, offset
    raise ValueError('varint_overflow')


def _field_value(data, offset, wire):
    if wire == 0:
        return _varint(data, offset)
    if wire == 2:
        size, offset = _varint(data, offset)
    elif wire in (1, 5):
        size = 8 if wire == 1 else 4
    else:
        raise ValueError('unsupported_wire')
    end = offset + size
    if end > len(data):
        raise ValueError('truncated_field')
    return data[offset:end], end


def _fields(data):
    offset = 0
    count = 0
    while offset < len(data):
        tag, offset = _varint(data, offset)
        number, wire = tag >> 3, tag & 7
        count += 1
        if not 1 <= number <= 536870911 or count > 4096:
            raise ValueError('field_limit')
        value, offset = _field_value(data, offset, wire)
        yield number, wire, value


def _packed_types(wire, value):
    if wire == 0:
        values = [value]
    elif wire == 2:
        offset, values = 0, []
        while offset < len(value):
            item, offset = _varint(value, offset)
            values.append(item)
            if len(values) > 32:
                raise ValueError('enum_limit')
    else:
        raise ValueError('enum_wire')
    if any(item == 0 or item > 2147483647 for item in values):
        raise ValueError('invalid_enum')
    return [TYPES.get(item, 'OTRA_AMENAZA') for item in values]


def _threat(data):
    url, types = None, []
    for number, wire, value in _fields(data):
        if number == 1:
            if wire != 2 or url is not None:
                raise ValueError('url_field')
            url = value.decode('utf-8')
        elif number == 2:
            types.extend(_packed_types(wire, value))
    if not url or not types or len(types) > 32:
        raise ValueError('incomplete_threat')
    return {'url': url, 'threatTypes': types}


def _duration(data):
    components = {}
    for number, wire, value in _fields(data):
        if number in (1, 2):
            if wire != 0 or number in components:
                raise ValueError('duration_field')
            components[number] = value
    seconds, nanos = components.get(1, 0), components.get(2, 0)
    if seconds > 86400 or nanos > 999999999 or (seconds == 86400 and nanos):
        raise ValueError('duration_range')
    return f'{seconds}.{nanos:09d}s'


def decode_response(body, content_type):
    if len(body) > 65536:
        raise ValueError('body_limit')
    mime = content_type.split(';', 1)[0].strip().lower()
    if mime == 'application/json':
        return json.loads(body)
    if mime != 'application/x-protobuf':
        raise ValueError('unsupported_content_type')
    return _search_response(body)


def _search_response(body):
    threats, duration = [], None
    for number, wire, value in _fields(body):
        if number in (1, 2) and wire != 2:
            raise ValueError('response_wire')
        if number == 1:
            threats.append(_threat(value))
        elif number == 2:
            if duration is not None:
                raise ValueError('duplicate_duration')
            duration = _duration(value)
    if duration is None:
        raise ValueError('missing_duration')
    return {'threats': threats, 'cacheDuration': duration}
