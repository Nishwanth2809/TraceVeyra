"""Offline service ranking. No ground-truth fault or scenario metadata enters this module."""
from statistics import median
from sklearn.ensemble import IsolationForest

SERVICES = ('Checkout', 'Payments', 'Activation')

class Engine:
    def __init__(self, healthy):
        self.models = {}
        for name in SERVICES:
            samples = [[s['self']] for r in healthy for s in r['spans'] if s['name'] == name]
            model = IsolationForest(random_state=17, n_estimators=48).fit(samples)
            self.models[name] = model, median(x[0] for x in samples)

    def rank(self, spans, mode):
        rows = []
        for s in spans:
            name = s['name']
            model, typical = self.models[name]
            signals = {}
            if mode != 'status':
                # Use the detector only for unusually long durations, not fast outliers.
                unusual = model.predict([[s['self']]])[0] == -1 and s['self'] > 2*typical
                signals['delay'] = float(unusual)
            if mode == 'full':
                signals['error log'] = float(bool(s['log']))
            signals['failed request'] = float(s['status'] >= 500)
            weights = {'delay': .45, 'error log': .35, 'failed request': .20}
            fixed = sum(weights[k]*v for k,v in signals.items())
            adaptive = fixed/sum(weights[k] for k in signals)
            rows.append(dict(name=name, status=s['status'], ms=s['ms'] if mode!='status' else None,
                             self_ms=s['self'] if mode!='status' else None, typical=round(typical,1),
                             log=s['log'] if mode=='full' else None, reasons=[k for k,v in signals.items() if v],
                             fixed=round(fixed,3),adaptive=round(adaptive,3)))
        rows.sort(key=lambda r:-r['adaptive'])
        def decide(key):
            ordered = sorted(rows,key=lambda r:-r[key])
            if not any(r['status'] >= 500 for r in ordered):
                return 'Healthy'
            if ordered[0][key] < .7 or (len(ordered)>1 and ordered[0][key]-ordered[1][key]<.1):
                return 'Inconclusive'
            return ordered[0]['name']
        return {'ranking':rows,'fixed':decide('fixed'),'adaptive':decide('adaptive')}
