from store import connect

db = connect('demo.db')

for row in db.execute("""
    SELECT event_type, COUNT(*) AS n
    FROM events
    GROUP BY event_type
"""):
    print(row['event_type'], row['n'])


print("\nrefunds without refund_committed:")

for row in db.execute("""
    SELECT r.request_id
    FROM refunds r
    LEFT JOIN events e
      ON r.request_id = e.request_id
      AND e.event_type = 'refund_committed'
    WHERE e.request_id IS NULL
"""):
    print(row['request_id'])


print("\norders with more than one refund:")

for row in db.execute("""
    SELECT order_id, COUNT(*) AS n
    FROM refunds
    GROUP BY order_id
    HAVING COUNT(*) > 1
"""):
    print(row['order_id'], row['n'])
db.close()