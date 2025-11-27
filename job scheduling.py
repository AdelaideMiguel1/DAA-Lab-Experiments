
class Job:
    def __init__(self, job_id, deadline, profit):
        self.job_id = job_id
        self.deadline = deadline
        self.profit = profit

def job_scheduling(jobs):
    
    jobs.sort(key=lambda x: x.profit, reverse=True)
    n = len(jobs)
    result = [False] * n  
    job_order = [''] * n

    for job in jobs:
       
        for j in range(min(n, job.deadline) - 1, -1, -1):
            if not result[j]:
                result[j] = True
                job_order[j] = job.job_id
                break

    
    scheduled_jobs = [job_id for job_id in job_order if job_id != '']
    return scheduled_jobs

jobs = [
    Job('a', 2, 100),
    Job('b', 1, 19),
    Job('c', 2, 27),
    Job('d', 1, 25),
    Job('e', 3, 15)
]

scheduled = job_scheduling(jobs)
print("Scheduled jobs:", scheduled)