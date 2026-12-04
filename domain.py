from dataclasses import dataclass, asdict
from hashlib import sha256
import json

@dataclass(frozen=True)
class Request:
    request_id: str
    customer_id: str
    order_id: str
    amount_agorot: int
    currency: str
    action: str

@dataclass(frozen=True)
class Order:
    customer_id: str
    amount_agorot: int
    delivered_days_ago: int
    delivered: bool = True

ORDERS = {
    'O1': Order('C1', 12000, 5),
    'O2': Order('C2', 85000, 10),
    'O3': Order('C3', 9000, 45),
    'O4': Order('C4', 50000, 3),
    'O5': Order('C5', 85000, 1, False),
}

def mock_propose(request_id, customer_id, order_id, amount):
    return dict(request_id=request_id, customer_id=customer_id,
                order_id=order_id, amount_agorot=amount,
                currency='ILS', action='refund')

def validate(raw):
    expected = set(Request.__dataclass_fields__)

    if not isinstance(raw, dict) or set(raw) != expected:
        raise ValueError('invalid fields')

    # check every string field and the amount.
    for field in ['request_id', 'customer_id', 'order_id', 'currency', 'action']:
        if not isinstance(raw[field], str) or not raw[field].strip():
            raise ValueError('invalid string')
    if not isinstance(raw['amount_agorot'], int) or isinstance(raw['amount_agorot'], bool):
        raise ValueError('invalid amount')
    if raw['amount_agorot'] <= 0:
        raise ValueError('invalid amount')
    # enforce currency == ILS and action == refund.
    if raw['currency'] != 'ILS':
        raise ValueError('invalid currency')
    if raw['action'] != 'refund':
        raise ValueError('invalid action')
    return Request(**raw)

def action_hash(req):
    body = json.dumps(asdict(req), sort_keys=True,
                      separators=(',', ':'), ensure_ascii=True)
    return sha256(body.encode('utf-8')).hexdigest()
