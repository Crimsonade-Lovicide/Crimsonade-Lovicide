"""L3B (s25): closing image. A one-storey house alone at dusk, porch light on. Generic: not a model of the house
Richard Loving built, whose exact look and siting are not in the record we hold. Label: illustration."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l3_house import *

if __name__ == '__main__':
    run('L3B', lambda: build(newer=True))
