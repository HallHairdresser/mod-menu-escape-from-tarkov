"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Quest Tracker': 'Preset Quest Tracker on the Escape From Tarkov page.',
    'Extract Radar': 'Extract Radar for Escape From Tarkov.',
    'Loot ESP': 'Loot ESP for Escape From Tarkov.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# s2qt-3f48
