from domain import ORDERS, action_hash

LIMIT = 50000
TTL = 180
APPROVERS = {'manager-demo'}

def decide(req):
    order = ORDERS.get(req.order_id)

    if order is None:
        return 'DENY'

    # customer matches, delivered, 0 <= age <= 30,
    # amount matches the order.
    if req.customer_id != order.customer_id:
        return 'DENY'
    if not order.delivered:
        return 'DENY'
    if order.delivered_days_ago < 0 or order.delivered_days_ago > 30:
        return 'DENY'
    if req.amount_agorot != order.amount_agorot:
        return 'DENY'
    # if amount > LIMIT return APPROVAL_REQUIRED.
    if req.amount_agorot > LIMIT:
        return 'APPROVAL_REQUIRED'

    return 'ALLOW'  # only after all checks

def approval_valid(req, approval, now):
    if approval is None:
        return False

    # trusted approver_id, exact action_hash,
    # issued_at <= now < expires_at,


    if approval['approver_id'] not in APPROVERS:
        return False
    if approval['action_hash'] != action_hash(req):
        return False
    
    if not approval['issued_at'] <= now < approval['expires_at']:
        return False
    
    # 0 < expires_at - issued_at <= TTL.
    if not 0 < approval['expires_at'] - approval['issued_at'] <= TTL:
        return False
    
    # Return True only when all checks pass.
    return True

def grant(db, req, approval_id, approver_id, now):
    if approver_id not in APPROVERS or decide(req) != 'APPROVAL_REQUIRED':
        raise ValueError('not authorized')
    with db:
        db.execute('INSERT INTO approvals VALUES (?,?,?,?,?)',
                   (approval_id, action_hash(req), approver_id,
                    now, now + TTL))
        db.execute('INSERT INTO events VALUES (?,?,?)',
                   (req.request_id, 'approval_granted', now))
