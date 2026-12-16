# Verdieping voor de grotere plaatsen (bovenop stad_diep.py): slug -> (zin onder de kop, [(tussenkop, alinea), ...])
from stad_diep2_gld import GLD
from stad_diep2_nb import NB
from stad_diep2_zh import ZH
from stad_diep2_nh import NH
from stad_diep2_utfl import UTFL
PLAATSDIEP = {}
PLAATSDIEP.update(GLD)
PLAATSDIEP.update(NB)
PLAATSDIEP.update(ZH)
PLAATSDIEP.update(NH)
PLAATSDIEP.update(UTFL)
