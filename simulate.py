import heapq
import math

def simulate(n=12, interval=2, approvers=1, approval=True):
    available = [0.0] * approvers
    heapq.heapify(available)
    latencies, waits = [], []
    for i in range(n):
        arrival = i * interval
        ready = arrival + 2
     
        


        # if approval needed, pop earliest free worker;
        if approval:
            # start=max(ready, free); finish=start+6; push finish.
            free = heapq.heappop(available)
            start = max(ready, free)
            finish = start + 6
            heapq.heappush(available, finish)
            wait = start - ready
        else:
            # Otherwise finish=ready and wait=0.
            finish = ready
            wait = 0

        # Append wait and latency=finish+1-arrival.
        waits.append(wait)
        latencies.append(finish + 1 - arrival)
        

    ordered = sorted(latencies)
    return dict(p95=ordered[math.ceil(.95*n)-1],
                max_wait=max(waits),
                violations=sum(x > 10 for x in latencies))

if __name__ == '__main__':
    for name, interval, workers, approval in [
        ('normal', 8, 1, True), ('spike', 2, 1, True),
        ('scaled', 2, 3, True), ('auto_low_risk', 2, 1, False)
    ]:
        print(name, simulate(12, interval, workers, approval))
