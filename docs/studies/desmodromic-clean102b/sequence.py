from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
import numpy as np
def divide(g,members,pre=()):
    # Contract only declared stock machined as one body or procured with its shaft.
    # A sink SCC has no directed path obstruction to the set left on the bench.
    units={n:(n,) for n in members}
    for gr in pre:
        for n in gr:del units[n]
        units[' & '.join(gr)]=tuple(gr)
    def rec(ids):
        if len(ids)==1:return dict(unit=list(units[ids[0]]))
        options=[]
        for k,rows in g.items():
            adj=np.array([[any(b in rows[a] for a in units[n] for b in units[m]) if n!=m else False for m in ids] for n in ids],dtype=bool)
            cnt,tags=connected_components(csr_matrix(adj),directed=True,connection='strong')
            for i in range(cnt):
                a=np.flatnonzero(tags==i);b=np.flatnonzero(tags!=i)
                if len(b) and not adj[np.ix_(a,b)].any():options.append((len(a),k,list(a),list(b)))
        if not options:return dict(trapped=[x for n in ids for x in units[n]])
        _,k,a,b=min(options)
        return dict(pull=k,moving=[x for i in a for x in units[ids[i]]],left=[x for i in b for x in units[ids[i]]],bench=[rec([ids[i] for i in a]),rec([ids[i] for i in b])])
    return rec(list(units))
def traps(d):
    if 'trapped' in d:return [d['trapped']]
    return sum((traps(z) for z in d.get('bench',[])),[])
if __name__=='__main__':
    import json
    d=json.load(open('pulls.json'));g=d['blockers']
    parts=[n for n in g['+X'] if not n.startswith('driver ') and n not in ('lower cover','upper cover') and not n.startswith('cover screw')]
    print(traps(divide(g,parts)))
