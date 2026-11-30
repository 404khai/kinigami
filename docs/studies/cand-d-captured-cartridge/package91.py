"""Adapter for the peer's archived head; 'upstream91' in the peer zip is this study."""
import sys,types
import cage91
from cage91 import h
u=types.ModuleType('upstream91');u.cage91=cage91;sys.modules['upstream91']=u
import head92
def book():
 b=h.Book();head92.local(b);return b
