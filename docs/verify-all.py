"""Run the explicit regression suite and print Git blob identities.
Requires numpy, scipy, sympy in addition to the standard library.
Run from any directory: python docs/verify-all.py
"""
from pathlib import Path
from hashlib import sha1
from subprocess import run
import sys
import numpy
import scipy
import sympy

SCRIPTS=(
    'verify-constructive.py','verify-coupled.py','verify-audit.py',
    'verify-joint.py','verify-exchange.py','verify-prospective.py',
    'verify-sequential.py','verify-closure.py','verify-dynamic.py',
    'verify-refinement.py','verify-network.py',
    'verify-sweep.py','verify-evidence-sweep.py','verify-interface-sweep.py',
    'verify-mip-sweep.py','verify-task-refinement.py',
    'verify-factored-refinement.py',
    'verify-measurement-certificates.py','verify-profile-envelopes.py',
    'verify-certificate-adversarial.py','verify-independent-sensor-audit.py',
    'verify-interface-cost-audit.py',
    'verify-profile-audit.py','verify-order-audit.py','verify-certificate-crosscheck.py',
    'verify-frontier-domain.py',
)


def main():
    if not __debug__:
        raise RuntimeError('Assertions must remain enabled; do not use -O.')
    here=Path(__file__).resolve().parent
    print('Python',sys.version.split()[0],'NumPy',numpy.__version__,
          'SciPy',scipy.__version__,'SymPy',sympy.__version__,flush=True)
    for name in SCRIPTS:
        path=here/name
        data=path.read_bytes()
        blob=sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        print('\n===',name,blob,'===',flush=True)
        run([sys.executable,str(path)],cwd=here,check=True)
    print('\nAll',len(SCRIPTS),'regression scripts completed successfully.',flush=True)


if __name__=='__main__': main()
