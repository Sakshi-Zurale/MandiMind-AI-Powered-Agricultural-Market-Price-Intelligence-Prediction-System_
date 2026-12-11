import sys
from services import core
print(core.import_csv(core.db(),sys.argv[1]))
