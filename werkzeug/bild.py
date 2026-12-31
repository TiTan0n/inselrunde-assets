"""python3 bild.py ziel.jpg az el glb...: Einzelansicht zum Pruefen."""
import sys, os; from kit import *; import blend
if __name__ == '__main__': blend.preview(os.path.relpath(sys.argv[1], ROOT), [os.path.relpath(os.path.abspath(f), ROOT) for f in sys.argv[4:]], az=float(sys.argv[2]), el=float(sys.argv[3]), spp=10, w=800, h=480, person='-p' in os.environ.get('P', '-p'))
