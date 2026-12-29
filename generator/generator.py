#!/usr/bin/env python3
import sys,json
s=' '.join(sys.argv[1:]) or 'Binary Computation Amid'
print(json.dumps({'subject':s,'gauntlet':'Binary Computation Amid','forms':['normal','2.0','phone'],'databases':4,'simulator':'honestly labeled'},indent=2))
