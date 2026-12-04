import sqlite3
from domain import action_hash
from policy import decide, approval_valid
from store import receipt

class Denied(Exception):
    pass

class UnknownOutcome(Exception):
    pass

def execute(db, req, approval_id, now, lose_reply=False):
    db.execute('BEGIN IMMEDIATE')

    try:
        existing = receipt(db, req)

        if existing is not None:
            db.commit()
            return existing['receipt_id']

        decision = decide(req)

        # deny DENY; for APPROVAL_REQUIRED, query
        # approvals by approval_id and call approval_valid.
        # If invalid, raise Denied('approval required').
        if decision == 'DENY':
            raise Denied('policy denied')

        if decision == 'APPROVAL_REQUIRED':
            approval = db.execute(
                'SELECT * FROM approvals WHERE approval_id=?',
                (approval_id,)
            ).fetchone()

            if not approval_valid(req, approval, now):
                raise Denied('approval required')

        rid = 'receipt-' + req.request_id

        db.execute(
            'INSERT INTO refunds VALUES (?,?,?,?)',
            (req.request_id, req.order_id, action_hash(req), rid)
        )

        # insert refund_committed event in same transaction.
        db.execute(
            'INSERT INTO events VALUES (?,?,?)',
            (req.request_id, 'refund_committed', now)
        )

        db.commit()

    except sqlite3.IntegrityError as exc:
        db.rollback()
        raise Denied('duplicate order or request') from exc

    except Exception:
        db.rollback()
        raise

    if lose_reply:
        raise UnknownOutcome('reply lost after commit')

    return rid
