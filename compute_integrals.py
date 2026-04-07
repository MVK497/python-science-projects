import numpy as np
from pyscf import gto

mol = gto.M(
    atom='O 0.000000 0.000000 0.000000; H 0.757000 0.586000 0.000000; H -0.757000 0.586000 0.000000',
    basis='sto-3g',
    unit='Angstrom',
    verbose=0,
)

nbf = mol.nao_nr()
S = mol.intor('int1e_ovlp')
T = mol.intor('int1e_kin')
V = mol.intor('int1e_nuc')
H = T + V
eri = mol.intor('int2e')

print('nbf', nbf)
print('S = [')
for row in S:
    print('  [' + ', '.join(f'{x:.12f}' for x in row) + '],')
print(']')
print('T = [')
for row in T:
    print('  [' + ', '.join(f'{x:.12f}' for x in row) + '],')
print(']')
print('V = [')
for row in V:
    print('  [' + ', '.join(f'{x:.12f}' for x in row) + '],')
print(']')
print('ERI[0,0,0,0] =', eri[0,0,0,0])
print('Done')
