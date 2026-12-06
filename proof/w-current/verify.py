"""Standalone exact replay of static W-current certificates.
encaje: SymPy proves algebraic witness identities; Fraction encloses sin.
Imports no producer. Functional implications are proved in PROOF.txt.
"""
from fractions import Fraction as Q
from functools import lru_cache
from copy import deepcopy
from pathlib import Path
import argparse,json,re
import sympy as s

EXPECTED_MODEL={'L5':'1','transverse_momentum':'0','metric':'canonical L2',
 'connection':'D = d/dx + theta K','K':[[0,0,-1],[0,0,0],[1,0,0]],
 'G4':[[1,-1,0],[-1,1,0],[0,0,0]],
 'boundary':'f3(0)=f3(1)=0; (Df)even(0)=mu G f(0); (Df)even(1)=0',
 'source_gauge':'original connection gauge','sources':['e1','e2','(e1+e2)/sqrt(2)'],
 'scope':'Static transverse response to constant volume sources; no physical fermion matching or vacuum claim.'}

def fail_unless(ok,name):
    if not ok: raise ValueError(name)

@lru_cache(maxsize=1)
def functional_checks():
    x,t,m=s.symbols('x theta mu',positive=True);a,b=s.symbols('a b',real=True)
    K=s.Matrix([[0,0,-1],[0,0,0],[1,0,0]])
    G=s.Matrix([[1,-1,0],[-1,1,0],[0,0,0]])/4
    f=s.Matrix([a/t**2+b*((s.csc(t)**2-x)*s.cos(t*x)+x*s.cot(t)*s.sin(t*x)),
                a/t**2+b*(s.csc(t)**2+4/m+x-x*x/2),
                b*(x*s.cot(t)*s.cos(t*x)-(s.csc(t)**2-x)*s.sin(t*x))])
    D=lambda v:v.diff(x)+t*K*v
    checks=[]
    def equal(name,expr):
        terms=list(expr) if isinstance(expr,s.MatrixBase) else [expr]
        fail_unless(all(s.trigsimp(s.simplify(s.expand_trig(v)))==0 for v in terms),name)
        checks.append(name)
    equal('skew connection',K.T+K)
    equal('positive wall factorization',G-s.Matrix([1,-1,0])*s.Matrix([[1,-1,0]])/4)
    equal('three source ODEs',-D(D(f))-s.Matrix([a,b,0]))
    equal('left Dirichlet',f[2].subs(x,0));equal('right Dirichlet',f[2].subs(x,1))
    for i in (0,1):
        equal('left natural '+str(i),(D(f)-m*G*f)[i].subs(x,0))
        equal('right natural '+str(i),D(f)[i].subs(x,1))
    primitive=(s.csc(t)**2-x)*s.sin(t*x)/t-s.cos(t*x)/t**2+s.cot(t)*(-x*s.cos(t*x)/t+s.sin(t*x)/t**2)
    equal('source overlap primitive',primitive.diff(x)-(f[0]-a/t**2)/b)
    equal('cross overlap',primitive.subs(x,1)-primitive.subs(x,0)-t**-2)
    equal('second overlap',s.integrate(x-x*x/2,(x,0,1))-s.Rational(1,3))
    C=s.Matrix([[t**-2,t**-2],[t**-2,s.csc(t)**2+4/m+s.Rational(1,3)]])
    equal('response determinant',C.det()-t**-2*(s.csc(t)**2-t**-2+4/m+s.Rational(1,3)))
    L=s.Matrix([1,1,0])/s.sqrt(2);AL=-D(D(L))
    equal('constant L satisfies left wall',G*L)
    equal('constant L satisfies both even natural conditions',s.Matrix([D(L)[0],D(L)[1]]))
    equal('moment0',L.dot(L)-1);equal('moment1',L.dot(AL)-t*t/2)
    equal('moment2',AL.dot(AL)-t**4/2)
    equal('variance',AL.dot(AL)-L.dot(AL)**2-t**4/4)
    equal('constant eigenstate obstruction',-t*t*K*K*s.Matrix([a,a,0])-s.Matrix([t*t*a,0,0]))
    R=s.Matrix([[s.cos(t*x),0,s.sin(t*x)],[0,1,0],[-s.sin(t*x),0,s.cos(t*x)]])
    equal('orthogonal transport',R.T*R-s.eye(3));equal('transported connection',D(R))
    equal('transported source',R.T*s.Matrix([a,b,0])-s.Matrix([a*s.cos(t*x),b,a*s.sin(t*x)]))
    return tuple(checks)

def pair(raw):
    fail_unless(isinstance(raw,list) and len(raw)==2,'Interval shape')
    fail_unless(all(isinstance(q,str) and len(q)<3000 and re.fullmatch(r'-?\d+(?:/\d+|\.\d+)?',q) for q in raw),'Rational strings')
    lo,hi=map(Q,raw);fail_unless(lo<=hi,'Interval order');return lo,hi

def verify(data):
    fail_unless(isinstance(data,dict) and set(data)=={'schema','model','cases'},'Schema keys')
    fail_unless(data['schema']=='ghu-w-current-v1' and data['model']==EXPECTED_MODEL,'Model or scope')
    fail_unless(isinstance(data['cases'],list) and len(data['cases'])==9,'Nine certified queries')
    checks=list(functional_checks())
    def expect_interval(raw,lo,hi):
        fail_unless(isinstance(raw,dict) and set(raw)=={'bounds','display'},'Interval fields')
        fail_unless(pair(raw['bounds'])==(lo,hi),'Exact rational enclosure')
        dl,dh=pair(raw['display'])
        fail_unless(dl<=lo<=hi<=dh,'Displayed decimals must enclose exact bounds')
        fail_unless(all(re.fullmatch(r'\d+\.\d{6}',v) for v in raw['display']),'Six decimal outward format')
        fail_unless(lo-dl<Q(1,10**6) and dh-hi<Q(1,10**6),'Display padding')
    for i,row in enumerate(data['cases']):
        fail_unless(isinstance(row,dict) and set(row)=={'theta','mu','sin_bounds','matrix','responses','moments_L','tower_status','heavy_fraction'},'Query fields')
        ts=('1/10','1/5','1/4')[i//3];ms=('1/2','1','2')[i%3]
        fail_unless(row['theta']==ts and row['mu']==ms,'Uncertified query or ordering')
        t=Q(ts);m=Q(ms)
        fail_unless(0<t<=Q(1,4) and m>0,'Positive domain')
        # Independent recurrence, not the generator's powers/factorials sum.
        term=t;partial=Q();partials=[]
        for n in range(12):
            partial+=term;partials.append(partial)
            term=-term*t*t/((2*n+2)*(2*n+3))
        lo,hi=pair(row['sin_bounds'])
        fail_unless((lo,hi)==(partials[11],partials[10]) and 0<lo<hi<t,'Alternating-series witness')
        # The ratio is < 1 from the first term onward; proof supplies sin bracket.
        fail_unless(t*t/6<1,'Decreasing alternating terms')
        a=1/t**2;b_lo=1/hi**2+4/m+Q(1,3);b_hi=1/lo**2+4/m+Q(1,3)
        fail_unless(isinstance(row['matrix'],list) and len(row['matrix'])==3,'Symmetric matrix entries')
        fail_unless(isinstance(row['responses'],list) and len(row['responses'])==3,'Source count')
        for cell,low,high in zip(row['matrix'],(a,a,b_lo),(a,a,b_hi)):expect_interval(cell,low,high)
        for cell,low,high in zip(row['responses'],(a,b_lo,(3*a+b_lo)/2),(a,b_hi,(3*a+b_hi)/2)):expect_interval(cell,low,high)
        fail_unless(row['moments_L']==list(map(str,(Q(1),t*t/2,t**4/2,t**4/4))),'Spectral moments')
        fail_unless(a*(b_lo-a)>0,'Certified positive determinant')
        fail_unless(row['tower_status']=='nonzero_for_each_nonzero_constant_source' and row['heavy_fraction']=='not_computed','Conclusion scope')
        checks.append('all intervals, displays, moments and scope: theta='+ts+', mu='+ms)
    return {'status':'VERIFIED','checks':checks,'method':'exact witness identities and rational Taylor enclosures, with PROOF.txt continuous argument'}

def self_test(data):
    mutations=[]
    for field,value in [('theta','0'),('theta','1/3'),('mu','0'),('mu','-1'),('mu','3'),('heavy_fraction','0'),('tower_status','decoupled')]:
        bad=deepcopy(data);bad['cases'][0][field]=value;mutations.append(bad)
    for field,value in [('L5','2'),('metric','boundary kinetic'),('source_gauge','unchanged twisted source'),('scope','Physical prediction')]:
        bad=deepcopy(data);bad['model'][field]=value;mutations.append(bad)
    bad=deepcopy(data);bad['model']['K'][0][2]=1;mutations.append(bad)
    bad=deepcopy(data);bad['cases'][0]['sin_bounds'].reverse();mutations.append(bad)
    for path in [('matrix',0,'bounds'),('matrix',2,'display'),('responses',2,'bounds'),('responses',0,'display')]:
        bad=deepcopy(data);field,index,key=path;bad['cases'][0][field][index][key]=['0.000000','0.000000'];mutations.append(bad)
    bad=deepcopy(data);bad['cases'][0]['moments_L'][3]='0';mutations.append(bad)
    bad=deepcopy(data);bad['cases'].reverse();mutations.append(bad)
    bad=deepcopy(data);bad['cases'].pop();mutations.append(bad)
    for bad in mutations:
        try: verify(bad)
        except (ValueError,TypeError,ZeroDivisionError): continue
        raise AssertionError('Corruption accepted')
    return len(mutations)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('certificate');ap.add_argument('--self-test',action='store_true')
    args=ap.parse_args();data=json.loads(Path(args.certificate).read_text(encoding='utf-8'))
    receipt=verify(data)
    if args.self_test:receipt['negative_checks']=self_test(data)
    print(json.dumps(receipt,indent=2))
