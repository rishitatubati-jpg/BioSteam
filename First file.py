from biosteam import*

# Set thermodynamic properties
settings.set_thermo(['water', 'ethanol'])

# Create inlet streams
s1 = Stream(
    's1',
    water=1,
    ethanol=1,
    units='kmol/hr'
)

s2 = Stream(
    's2',
    water=1,
    ethanol=2,
    units='kmol/hr'
)

# Create mixer
mixer = Mixer(
    'mixer',
    ins=[s1, s2]
)

# Create flash unit
flash = Flash(
    'flash',
    ins=mixer-0,
    T=324,
    P=101325
)

# Create and simulate system
sys = System(
    'sys',
    path=(mixer, flash)
)

sys.simulate()

# Display results
sys.show()