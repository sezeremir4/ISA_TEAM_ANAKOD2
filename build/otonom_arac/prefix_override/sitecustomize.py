import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/isateam/ISA_TEAM_ANA_KOD/install/otonom_arac'
