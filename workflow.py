from domain import validate
from policy import decide
from store import register, set_state, lookup, receipt
from gateway import execute, Denied, UnknownOutcome

def run(db, raw, now, approval_id=None, lose_reply=False):
    req = validate(raw)
    state = register(db, req, now)

    # if SUCCEEDED or REJECTED, return state.
    if state in {'SUCCEEDED', 'REJECTED'}:
        return state

    # if UNKNOWN or EXECUTING, return UNKNOWN.
    if state in {'UNKNOWN', 'EXECUTING'}:
        return 'UNKNOWN'

    decision = decide(req)

    # DENY -> persist REJECTED and return it.
    if decision == 'DENY':
        set_state(db, req, 'REJECTED', now)
        return 'REJECTED'

    # APPROVAL_REQUIRED with no approval_id ->
    # persist AWAITING_APPROVAL and return it.
    if decision == 'APPROVAL_REQUIRED' and approval_id is None:
        set_state(db, req, 'AWAITING_APPROVAL', now)
        return 'AWAITING_APPROVAL'

    set_state(db, req, 'EXECUTING', now)

    try:
        execute(db, req, approval_id, now, lose_reply)
        result = 'SUCCEEDED'
    except Denied:
        result = 'REJECTED'
    except UnknownOutcome:
        result = 'UNKNOWN'

    set_state(db, req, result, now)
    return result

def reconcile(db, raw, now):
    req = validate(raw)
    row = lookup(db, req)
    if row is None:
        raise ValueError('unknown request')
    if row['state'] not in {'UNKNOWN', 'EXECUTING'}:
        return row['state']
    if receipt(db, req) is not None:
        set_state(db, req, 'SUCCEEDED', now)
        return 'SUCCEEDED'
    # No proof of nonexecution in a general distributed system.
    set_state(db, req, 'UNKNOWN', now)
    return 'UNKNOWN'
