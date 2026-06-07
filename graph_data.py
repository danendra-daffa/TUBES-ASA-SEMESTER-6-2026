graph = {
    'KNO': {'CGK': 1410, 'PNK': 760},
    'CGK': {'KNO': 1410, 'SUB': 690, 'YIA': 420},
    'PNK': {'KNO': 760, 'BDJ': 520},
    'BDJ': {'PNK': 520, 'BPN': 480},
    'BPN': {'BDJ': 480, 'UPG': 310},
    'SUB': {'CGK': 690, 'DPS': 320, 'UPG': 780, 'YIA': 300},
    'YIA': {'CGK': 420, 'SUB': 300},
    'DPS': {'SUB': 320, 'UPG': 620},
    'UPG': {'SUB': 780, 'DPS': 620, 'BPN': 310, 'MDC': 590},
    'MDC': {'UPG': 590}
}

heuristic = {
    'KNO': 1900,
    'CGK': 1400,
    'PNK': 1100,
    'BDJ': 700,
    'BPN': 300,
    'SUB': 780,
    'YIA': 950,
    'DPS': 620,
    'UPG': 0,
    'MDC': 590
}