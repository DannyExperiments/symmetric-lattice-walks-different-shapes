from math import cos, sin, pi
from itertools import product
subtitle='Random walks on the integer lattice'
title='One top layer changes from a triangle to a hexagon'
formula='At r = 2, the mixed signs'
alt='The two green polygons are the top and bottom faces for the signs + and −. The gold dots are middle-layer steps. Switching to two positive signs makes each green face a triangle without changing any return probability.'
notes=['The two green polygons are the top and bottom', 'faces for the signs + and −. The gold dots are', 'middle-layer steps. Switching to two positive', 'signs makes each green face a triangle without', 'changing any return probability.']
lines=[]
dots=[]
labels=[]
poly=[(-2,0),(0,-2),(1,-2),(1,0),(0,1),(-2,1)]
for sign in [-1,1]:
    face=[(sign*x*.55,sign*y*.55,sign*.9) for x,y in poly]
    lines.append(('curve',face+[face[0]]))
    dots.extend(('open',p) for p in face)
for x in [-.55,.55]:dots.append(('focus',(x,0,0)))
