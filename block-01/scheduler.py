def pick(jobs, available, remaining):
    if not available:
        return None
    eligible = [j for j in jobs if j['cost'] < remaining]
    return min(eligible, key=lambda j: j['priority'])['id'] if eligible else None
