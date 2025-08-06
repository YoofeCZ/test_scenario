import datetime
import importlib.util
from datetime import datetime
from typing import Any
import aiviro
import io
from numpy import np
import typing
import time
from types import ModuleType
import sys
IMAGE_1 = np.load(io.BytesIO(b"\x93NUMPY\x01\x00v\x00{'descr': '|u1', 'fortran_order': False, 'shape': (14, 14, 3), }                                                     \n\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xa7\xa3\xaf\x96\x92\x9e\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\x96\x92\x9e\xa7\xa3\xaf\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xa0\x9c\xa8GCO\x98\x94\xa0\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\x98\x94\xa0GCO\xa0\x9c\xa8\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\x9c\x98\xa4GCO\x9c\x98\xa4\xff\xf9\xff\xff\xf9\xff\x9c\x98\xa4GCO\x9c\x98\xa4\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\x96\x92\x9eGCO\xa1\x9d\xa9\xa0\x9c\xa8GCO\x96\x92\x9e\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\x96\x92\x9eGCOGCO\x96\x92\x9e\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\x96\x92\x9eGCOGCO\x96\x92\x9e\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\x96\x92\x9eGCO\xa1\x9d\xa9\xa0\x9c\xa8GCO\x96\x92\x9e\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\x9c\x98\xa4GCO\x9c\x98\xa4\xff\xf9\xff\xff\xf9\xff\x9c\x98\xa4GCO\x9c\x98\xa4\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xa0\x9c\xa8GCO\x96\x92\x9e\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\x96\x92\x9eGCO\xa0\x9c\xa8\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xa7\xa3\xaf\x96\x92\x9e\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\x96\x92\x9e\xa7\xa3\xaf\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xff\xf9\xff\xfd\xf9\xff\xfd\xf9\xff\xff\xf9\xff\xff\xf9\xff"))
IMAGE_2 = np.load(io.BytesIO(b"\x93NUMPY\x01\x00v\x00{'descr': '|u1', 'fortran_order': False, 'shape': (28, 21, 3), }                                                     \n\xfc\xfc\xfc\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfc\xfc\xfc\xf8\xf8\xf8\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfc\xfc\xfc\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfd\xfd\xfd\xff\xff\xff\xfc\xfc\xfc\xfe\xfe\xfe\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xfc\xfc\xfc\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfc\xfc\xfc\xff\xff\xff\xe7\xe7\xe7\xb0\xb0\xb0\xef\xef\xef\xd6\xd6\xd6___jjj\x80\x80\x80\xc0\xc0\xc0\xf9\xf9\xf9\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xff\xed\xed\xed888\x00\x00\x00\x00\x00\x00|||\xb8\xb8\xb8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xd1\xd1\xd1\xfe\xfe\xfe\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xff\xd1\xd1\xd1\xe8\xe8\xe8\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00III\x10\x10\x10\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00\xc9\xc9\xc9\xfe\xfe\xfe\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xff\x9c\x9c\x9c\x00\x00\x00\xb8\xb8\xb8\x00\x00\x00\x18\x18\x18\x1a\x1a\x1a\x1a\x1a\x1a\x10\x10\x10\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00~~~\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfd\xfd\xfd\xe2\xe2\xe2\x00\x00\x00\x18\x18\x18\x00\x00\x00\x1b\x1b\x1b\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00\xb5\xb5\xb5\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xff\xa1\xa1\xa1\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00ppp\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfd\xfd\xfd\xe6\xe6\xe6\x00\x00\x00\x19\x19\x19\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x12\x12\x12PPP\x00\x00\x00\xf5\xf5\xf5\xfc\xfc\xfc\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfd\xfd\xfd\x97\x97\x97ZZZ\x0c\x0c\x0c\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x13\x13\x13KKK\x00\x00\x00\xdc\xdc\xdc\xfd\xfd\xfd\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xff\x00\x00\x00\x04\x04\x04\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x13\x13\x13\x00\x00\x00\xc5\xc5\xc5\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xff\x00\x00\x00\x18\x18\x18\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00\xb4\xb4\xb4\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xffqqq\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x16\x16\x16\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00~~~\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfe\xfe\xfe\xd4\xd4\xd4'''\x14\x14\x14\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x16\x16\x16\x02\x02\x02\x00\x00\x00\x00\x00\x00\x1a\x1a\x1a\x18\x18\x18\x00\x00\x00\xe9\xe9\xe9\xfd\xfd\xfd\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfe\xfe\xfe\xd0\xd0\xd0\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00\xe4\xe4\xe4\xee\xee\xee\xa7\xa7\xa7\x00\x00\x00\x1a\x1a\x1a\x00\x00\x00rrr\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfc\xfc\xfc\xfb\xfb\xfb\x00\x00\x00\x16\x16\x16\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00\xb0\xb0\xb0\xff\xff\xff\xf2\xf2\xf2\x00\x00\x00\x1a\x1a\x1a\x00\x00\x00\x9d\x9d\x9d\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xff\x83\x83\x83\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x18\x18\x18\x00\x00\x00\xde\xde\xde\xf9\xf9\xf9\x00\x00\x00\x00\x00\x00\x00\x00\x00\xdd\xdd\xdd\xfd\xfd\xfd\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfe\xfe\xfe\xd8\xd8\xd8\x00\x00\x00\x19\x19\x19\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x13\x13\x13\x00\x00\x00\xe9\xe9\xe9\xef\xef\xef\xa2\xa2\xa2sss\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xff\x81\x81\x81\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x0c\x0c\x0c\x00\x00\x00\xe9\xe9\xe9\xff\xff\xff\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xffppp\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x08\x08\x08\x00\x00\x00\xec\xec\xec\xfe\xfe\xfe\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xff\xff\xffNNN\x05\x05\x05\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x02\x02\x02\x00\x00\x00\xf4\xf4\xf4\xfc\xfc\xfc\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfb\xfc\xfc\xfc\xfb\xfb\xfb\x00\x00\x00\x17\x17\x17\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00kkk\xff\xff\xff\xfb\xfb\xfb\xfb\xfb\xfb\xfc\xfc\xfc\xfc\xfc\xfc\xfb\xfb\xfb\xfe\xfe\xfe\xd0\xd0\xd0\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00\xd7\xd7\xd7\xfe\xfe\xfe\xfc\xfc\xfc\xf8\xf8\xf8\xf6\xf6\xf6\xfc\xfc\xfc\xff\xff\xffRRR\x00\x00\x00\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x00\x00\x00\x8e\x8e\x8e\xff\xff\xff\xf6\xf6\xf6\xfe\xfe\xfe\xff\xff\xff\xfc\xfc\xfc\xb7\xb7\xb7\x00\x00\x00\x00\x00\x00\x19\x19\x19\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x19\x19\x19\x00\x00\x00\x00\x00\x00www\xfd\xfd\xfd\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xdc\xdc\xdcsss\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00sss\xdc\xdc\xdc\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xf9\xf9\xf9\xdb\xdb\xdb\xb8\xb8\xb8\x8b\x8b\x8b~~~~~~\x8b\x8b\x8b\xb8\xb8\xb8\xdb\xdb\xdb\xf9\xf9\xf9\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff"))

def generate_default_variables() -> dict[str, typing.Any]:
    datetime_now = datetime.now()
    return {'CONSTANTS': {'FULL_DATE': datetime_now.date(), 'YEAR': datetime_now.strftime('%Y'), 'MONTH': datetime_now.strftime('%m'), 'DAY': datetime_now.strftime('%d'), 'DAY_OF_WEEK': int(datetime_now.strftime('%w')), 'DAY_OF_WEEK_NAME': datetime_now.strftime('%A'), 'START_TIME': datetime_now, 'IS_WORK_DAY': 0 <= datetime_now.weekday() <= 4, 'QUARTER': (datetime_now.month - 1) // 3 + 1, 'WEEK_NUMBER': datetime_now.isocalendar()[1]}}

def import_from_string(name: str, code: str, reload: bool=False) -> ModuleType:
    if name in sys.modules and (not reload):
        return sys.modules[name]
    spec = importlib.util.spec_from_loader(name, loader=None)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    exec(code, module.__dict__)
    sys.modules[name] = module
    return module
plugin001 = import_from_string('plugin001', """import aiviro
from typing import Any

def run(robot, variables: dict[str, Any]) -> None:
    # Zkontroluje dostupnost tlačítka "FILTR" během 30 sekund
    filt = robot.wait_for(
        aiviro.Text("Nebyly nalezeny", element_index=0),
        timeout=10,
        ignore_timeout_exception=True
    )
    # Uloží True, pokud bylo tlačítko nalezeno, jinak False
    variables["filter_exists"] = filt is not None
""")
plugin002 = import_from_string('plugin002', """import aiviro
from typing import Any

def run(robot, variables: dict[str, Any]) -> None:
    # Zkontroluje dostupnost tlačítka "FILTR" během 30 sekund
    filt = robot.wait_for(
        aiviro.Text("Nebyly nalezeny", element_index=0),
        timeout=10,
        ignore_timeout_exception=True
    )
    # Uloží True, pokud bylo tlačítko nalezeno, jinak False
    variables["filter_exists8"] = filt is not None
""")
plugin003 = import_from_string('plugin003', """import aiviro
from typing import Any

def run(robot, variables: dict[str, Any]) -> None:
    # Zkontroluje dostupnost tlačítka "FILTR" během 30 sekund
    filt = robot.wait_for(
        aiviro.Text("Nebyly nalezeny", element_index=0),
        timeout=10,
        ignore_timeout_exception=True
    )
    # Uloží True, pokud bylo tlačítko nalezeno, jinak False
    variables["filter_exists2"] = filt is not None
""")
plugin004 = import_from_string('plugin004', """import aiviro
from typing import Any

def run(robot, variables: dict[str, Any]) -> None:
    # Zkontroluje dostupnost tlačítka "FILTR" během 30 sekund
    filt = robot.wait_for(
        aiviro.Text("Nebyly nalezeny", element_index=0),
        timeout=10,
        ignore_timeout_exception=True
    )
    # Uloží True, pokud bylo tlačítko nalezeno, jinak False
    variables["filter_exists3"] = filt is not None
""")
plugin005 = import_from_string('plugin005', """import aiviro
from typing import Any

def run(robot, variables: dict[str, Any]) -> None:
    # Zkontroluje dostupnost tlačítka "FILTR" během 30 sekund
    filt = robot.wait_for(
        aiviro.Text("Nebyly nalezeny", element_index=0),
        timeout=10,
        ignore_timeout_exception=True
    )
    # Uloží True, pokud bylo tlačítko nalezeno, jinak False
    variables["filter_exists"] = filt is not None
""")
plugin006 = import_from_string('plugin006', """import aiviro
from typing import Any

def run(robot, variables: dict[str, Any]) -> None:
    # Zkontroluje dostupnost tlačítka "FILTR" během 30 sekund
    filt = robot.wait_for(
        aiviro.Text("Nebyly nalezeny", element_index=0),
        timeout=10,
        ignore_timeout_exception=True
    )
    # Uloží True, pokud bylo tlačítko nalezeno, jinak False
    variables["filter_exists9"] = filt is not None
""")
plugin007 = import_from_string('plugin007', """import aiviro
from typing import Any

def run(robot, variables: dict[str, Any]) -> None:
    # Zkontroluje dostupnost tlačítka "FILTR" během 30 sekund
    filt = robot.wait_for(
        aiviro.Text("Nebyly nalezeny", element_index=0),
        timeout=10,
        ignore_timeout_exception=True
    )
    # Uloží True, pokud bylo tlačítko nalezeno, jinak False
    variables["filter_exists2"] = filt is not None
""")
plugin008 = import_from_string('plugin008', """import aiviro
from typing import Any

def run(robot, variables: dict[str, Any]) -> None:
    # Zkontroluje dostupnost tlačítka "FILTR" během 30 sekund
    filt = robot.wait_for(
        aiviro.Text("Nebyly nalezeny", element_index=0),
        timeout=10,
        ignore_timeout_exception=True
    )
    # Uloží True, pokud bylo tlačítko nalezeno, jinak False
    variables["filter_exists3"] = filt is not None
""")

def main(robot: aiviro.DynamicRobot):
    aiviro.user_config.implicit_wait = 30
    robot.set_animation_timeout(30)
    variables = generate_default_variables()
    notifier_messages = []
    # Přepínání Shoptet zuty
    # Start section: Definitions
    variables['usernam'] = 'aiviro@westlogic.eu'
    variables['heslo'] = aiviro.Secret('AiviroZUTY6543')
    variables['stavUhrazeno'] = 'https://accounts.shopify.com/'
    variables['opvf_uhrazene'] = 'https://admin.shopify.com/store/zuty-romania/orders?query=DUP%C4%82%20PROPRIA%20FOTOGRAFIE&financial_status=paid&tag=Nov%C3%A1%20objedn%C3%A1vka'
    variables['opvf_neuhrazene'] = 'https://admin.shopify.com/store/zuty-romania/orders?query=DUP%C4%82%20PROPRIA%20FOTOGRAFIE&financial_status=unpaid&tag=Nov%C3%A1%20objedn%C3%A1vka'
    variables['doplatek_uhrazene'] = 'https://admin.shopify.com/store/zuty-romania/orders?query=Supliment&financial_status=paid&tag=Nov%C3%A1%20objedn%C3%A1vka'
    variables['doplatek_neuhrazene'] = 'https://admin.shopify.com/store/zuty-romania/orders?query=Supliment&financial_status=unpaid'
    variables['filtrovane_uhrazene'] = 'https://admin.shopify.com/store/zuty-romania/orders?financial_status=paid&tag=Nov%C3%A1%20objedn%C3%A1vka&tag_not=Do%C4%8Dasn%C3%A9'
    variables['filtrovane_neuhrazene'] = 'https://admin.shopify.com/store/zuty-romania/orders?financial_status=unpaid&tag=Nov%C3%A1%20objedn%C3%A1vka&tag_not=Do%C4%8Dasn%C3%A9'
    # End section: Definitions
    # Start section: Login to eshop
    robot.start_process(name='chrome')
    # Start section: Logout Login
    variables['AiviroMail'] = 'aiviro@westlogic.eu'
    variables['AiviroPass'] = aiviro.Secret('xa28s7LB')
    try:
        variables['restore'] = robot.get(aiviro.Text('Obnovit stránky'), ignore_exception=True).text
    except (AttributeError, KeyError):
        variables['restore'] = None
    if variables['restore']:
        robot.set_working_area(aiviro.CustomBox(aiviro.Text('Obnovit stránky'), x_min_offset=0, x_max_offset=162, y_min_offset=-6, y_max_offset=0))
        robot.click(aiviro.Image(IMAGE_1, matching_threshold=0.85, element_index=2))
        robot.set_working_area(None)
    try:
        variables['identity'] = robot.get(aiviro.Text('Ověřte svou totožnost'), ignore_exception=True).text
    except (AttributeError, KeyError):
        variables['identity'] = None
    if variables['identity']:
        robot.click(aiviro.Text('Ověřte svou totožnost'))
        robot.click(aiviro.Text('Znovu přihlásit'))
        robot.click(aiviro.Text('Další', element_index=1))
        robot.type_text(variables['AiviroPass'])
        robot.click(aiviro.Text('Další'))
    else:
        robot.click(aiviro.Image(IMAGE_2, matching_threshold=0.85, element_index=None))
        robot.click(aiviro.Text('Odhlásit se'))
        robot.click(aiviro.Text('Opětovné přihlášení'))
        robot.click(aiviro.Text('Další'))
        robot.type_text(aiviro.Input('Zadejte heslo'), variables['AiviroPass'])
        robot.click(aiviro.Text('Další'))
    # End section: Logout Login
    robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
    robot.type_text(variables['stavUhrazeno'])
    robot.key_shortcut(aiviro.key.ENTER)
    robot.click(aiviro.Text('Váš obchod'))
    robot.type_text(aiviro.Input('E-mail'), variables['usernam'])
    robot.key_shortcut(aiviro.key.ENTER)
    robot.clear_and_type(aiviro.Text(''), variables['heslo'])
    robot.key_shortcut(aiviro.key.ENTER)
    robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
    robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders')
    robot.key_shortcut(aiviro.key.ENTER)
    # Start section: Uhrazené
    robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
    robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=paid&tag=Nov%C3%A1%20objedn%C3%A1vka&query=%D0%9A%D0%B0%D1%80%D1%82%D0%B8%D0%BD%D0%B0%20%D0%BF%D0%BE%20%D1%81%D0%BE%D0%B1%D1%81%D1%82%D0%B2%D0%B5%D0%BD%D0%B0%20%D1%84%D0%BE%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F')
    robot.key_shortcut(aiviro.key.ENTER)
    plugin001.run(robot, variables)
    if variables['filter_exists']:
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=paid&tag=Nov%C3%A1%20objedn%C3%A1vka&query=%D0%94%D0%BE%D0%BF%D1%8A%D0%BB%D0%BD%D0%B8%D1%82%D0%B5%D0%BB%D0%BD%D0%BE%20%D0%BF%D0%BB%D0%B0%D1%89%D0%B0%D0%BD%D0%B5')
        robot.key_shortcut(aiviro.key.ENTER)
    else:
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=-5, x_max_offset=-23, y_min_offset=42, y_max_offset=39))
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=480, y_min_offset=43, y_max_offset=41))
        robot.wait_for(aiviro.Text('Přidat štítky'), timeout=30)
        robot.click(aiviro.Text('Přidat štítky'))
        robot.wait_for(aiviro.Button('Casto pouzivane'), timeout=30)
        robot.type_text('Dočasné')
        robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-392, x_max_offset=-500, y_min_offset=66, y_max_offset=37))
        robot.wait_for(aiviro.Button('Ulozit'), timeout=30)
        robot.click(aiviro.Text('Uložit'))
        robot.click(aiviro.CustomBox(aiviro.Text('Objednávky', element_index=1), x_min_offset=-8, x_max_offset=-105, y_min_offset=91, y_max_offset=82))
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=paid&tag=Nov%C3%A1%20objedn%C3%A1vka&query=%D0%94%D0%BE%D0%BF%D1%8A%D0%BB%D0%BD%D0%B8%D1%82%D0%B5%D0%BB%D0%BD%D0%BE%20%D0%BF%D0%BB%D0%B0%D1%89%D0%B0%D0%BD%D0%B5')
        robot.key_shortcut(aiviro.key.ENTER)
    plugin002.run(robot, variables)
    if variables['filter_exists8']:
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=paid&tag=Nov%C3%A1%20objedn%C3%A1vka&tag_not=Do%C4%8Dasn%C3%A9')
        robot.key_shortcut(aiviro.key.ENTER)
    else:
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=-5, x_max_offset=-23, y_min_offset=42, y_max_offset=39))
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=480, y_min_offset=43, y_max_offset=41))
        robot.wait_for(aiviro.Text('Přidat štítky'), timeout=30)
        robot.click(aiviro.Text('Přidat štítky'))
        robot.wait_for(aiviro.Button('Casto pouzivane'), timeout=30)
        robot.type_text('Dočasné')
        robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-392, x_max_offset=-500, y_min_offset=66, y_max_offset=37))
        robot.wait_for(aiviro.Button('Ulozit'), timeout=30)
        robot.click(aiviro.Text('Uložit'))
        robot.click(aiviro.CustomBox(aiviro.Text('Objednávky', element_index=1), x_min_offset=-8, x_max_offset=-105, y_min_offset=91, y_max_offset=82))
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=paid&tag=Nov%C3%A1%20objedn%C3%A1vka&tag_not=Do%C4%8Dasn%C3%A9')
        robot.key_shortcut(aiviro.key.ENTER)
    plugin003.run(robot, variables)
    if variables['filter_exists2']:
        pass
    else:
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=-5, x_max_offset=-23, y_min_offset=42, y_max_offset=39))
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=480, y_min_offset=43, y_max_offset=41))
        robot.wait_for(aiviro.Text('Přidat štítky'), timeout=30)
        robot.click(aiviro.Text('Přidat štítky'))
        robot.wait_for(aiviro.Button('Casto pouzivane'), timeout=30)
        robot.type_text('Exp')
        robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-416, x_max_offset=-558, y_min_offset=139, y_max_offset=114))
        robot.click(aiviro.Button('Ulozit'))
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=480, y_min_offset=43, y_max_offset=41))
        robot.wait_for(aiviro.Text('Odebrat štítky'), timeout=30)
        robot.click(aiviro.Text('Odebrat štítky'))
        robot.type_text('Nová')
        robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-417, x_max_offset=-558, y_min_offset=103, y_max_offset=79))
        robot.click(aiviro.Button('Ulozit'))
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=paid&tag=Do%C4%8Dasn%C3%A9')
        robot.key_shortcut(aiviro.key.ENTER)
        plugin004.run(robot, variables)
        if variables['filter_exists3']:
            pass
        else:
            robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=-4, x_max_offset=-22, y_min_offset=42, y_max_offset=37))
            robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=482, y_min_offset=41, y_max_offset=40))
            robot.wait_for(aiviro.Text('Odebrat štítky'), timeout=30)
            robot.click(aiviro.Text('Odebrat štítky'))
            robot.type_text('Dočasné')
            robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-414, x_max_offset=-557, y_min_offset=106, y_max_offset=79))
            robot.clear_text(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-282, x_max_offset=-422, y_min_offset=9, y_max_offset=-11))
            robot.type_text('Nová objednávka')
            robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-416, x_max_offset=-556, y_min_offset=106, y_max_offset=80))
            robot.click(aiviro.Button('Ulozit'))
    # End section: Uhrazené
    # Start section: Neuhrazené
    robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
    robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?tag=Nov%C3%A1%20objedn%C3%A1vka&query=%D0%9A%D0%B0%D1%80%D1%82%D0%B8%D0%BD%D0%B0%20%D0%BF%D0%BE%20%D1%81%D0%BE%D0%B1%D1%81%D1%82%D0%B2%D0%B5%D0%BD%D0%B0%20%D1%84%D0%BE%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F&financial_status=unpaid')
    robot.key_shortcut(aiviro.key.ENTER)
    plugin005.run(robot, variables)
    if variables['filter_exists']:
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=unpaid&tag=Nov%C3%A1%20objedn%C3%A1vka&query=%D0%94%D0%BE%D0%BF%D1%8A%D0%BB%D0%BD%D0%B8%D1%82%D0%B5%D0%BB%D0%BD%D0%BE%20%D0%BF%D0%BB%D0%B0%D1%89%D0%B0%D0%BD%D0%B5')
        robot.key_shortcut(aiviro.key.ENTER)
    else:
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=-5, x_max_offset=-23, y_min_offset=42, y_max_offset=39))
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=480, y_min_offset=43, y_max_offset=41))
        robot.wait_for(aiviro.Text('Přidat štítky'), timeout=30)
        robot.click(aiviro.Text('Přidat štítky'))
        robot.wait_for(aiviro.Button('Casto pouzivane'), timeout=30)
        robot.type_text('Dočasné')
        robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-392, x_max_offset=-500, y_min_offset=66, y_max_offset=37))
        robot.wait_for(aiviro.Button('Ulozit'), timeout=30)
        robot.click(aiviro.Text('Uložit'))
        robot.click(aiviro.CustomBox(aiviro.Text('Objednávky', element_index=1), x_min_offset=-8, x_max_offset=-105, y_min_offset=91, y_max_offset=82))
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=unpaid&tag=Nov%C3%A1%20objedn%C3%A1vka&query=%D0%94%D0%BE%D0%BF%D1%8A%D0%BB%D0%BD%D0%B8%D1%82%D0%B5%D0%BB%D0%BD%D0%BE%20%D0%BF%D0%BB%D0%B0%D1%89%D0%B0%D0%BD%D0%B5')
        robot.key_shortcut(aiviro.key.ENTER)
    plugin006.run(robot, variables)
    if variables['filter_exists9']:
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?query=%D0%A2%D0%B0%D0%BA%D1%81%D0%B0&financial_status=unpaid&tag=Nov%C3%A1%20objedn%C3%A1vka&tag_not=Do%C4%8Dasn%C3%A9&order=FINANCIAL_STATUS&orderDirection=ASCENDING')
        robot.key_shortcut(aiviro.key.ENTER)
    else:
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=-5, x_max_offset=-23, y_min_offset=42, y_max_offset=39))
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=480, y_min_offset=43, y_max_offset=41))
        robot.wait_for(aiviro.Text('Přidat štítky'), timeout=30)
        robot.click(aiviro.Text('Přidat štítky'))
        robot.wait_for(aiviro.Button('Casto pouzivane'), timeout=30)
        robot.type_text('Dočasné')
        robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-392, x_max_offset=-500, y_min_offset=66, y_max_offset=37))
        robot.wait_for(aiviro.Button('Ulozit'), timeout=30)
        robot.click(aiviro.Text('Uložit'))
        robot.click(aiviro.CustomBox(aiviro.Text('Objednávky', element_index=1), x_min_offset=-8, x_max_offset=-105, y_min_offset=91, y_max_offset=82))
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?query=%D0%A2%D0%B0%D0%BA%D1%81%D0%B0&financial_status=unpaid&tag=Nov%C3%A1%20objedn%C3%A1vka&tag_not=Do%C4%8Dasn%C3%A9&order=FINANCIAL_STATUS&orderDirection=ASCENDING')
        robot.key_shortcut(aiviro.key.ENTER)
    plugin007.run(robot, variables)
    if variables['filter_exists2']:
        pass
    else:
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=-5, x_max_offset=-23, y_min_offset=42, y_max_offset=39))
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=480, y_min_offset=43, y_max_offset=41))
        robot.wait_for(aiviro.Text('Přidat štítky'), timeout=30)
        robot.click(aiviro.Text('Přidat štítky'))
        robot.wait_for(aiviro.Button('Casto pouzivane'), timeout=30)
        robot.type_text('Exp')
        robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-416, x_max_offset=-558, y_min_offset=139, y_max_offset=114))
        time.sleep(5)
        robot.wait_for(aiviro.Text('Často používané'), timeout=30)
        robot.click(aiviro.CustomBox(aiviro.Text('Často používané'), x_min_offset=89, x_max_offset=-6, y_min_offset=435, y_max_offset=431))
        robot.click(aiviro.CustomBox(aiviro.Text('Vše'), x_min_offset=496, x_max_offset=482, y_min_offset=41, y_max_offset=40))
        robot.click(aiviro.Text('Odebrat štítky'))
        robot.type_text(aiviro.CustomBox(aiviro.Text('Často používané'), x_min_offset=-212, x_max_offset=-212, y_min_offset=-1, y_max_offset=-1), 'Nová')
        robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-417, x_max_offset=-558, y_min_offset=103, y_max_offset=79))
        robot.click(aiviro.Button('Ulozit'))
        robot.key_shortcut(aiviro.key.LEFT_CONTROL.KEY_L)
        robot.type_text('https://admin.shopify.com/store/zuty-bulgaria/orders?financial_status=paid&tag=Do%C4%8Dasn%C3%A9')
        robot.key_shortcut(aiviro.key.ENTER)
        plugin008.run(robot, variables)
        if variables['filter_exists3']:
            pass
        else:
            robot.click(aiviro.CustomBox(aiviro.Text('Objednávky', element_index=1), x_min_offset=-7, x_max_offset=-105, y_min_offset=94, y_max_offset=82))
            robot.click(aiviro.CustomBox(aiviro.Text('Objednávky', element_index=1), x_min_offset=491, x_max_offset=393, y_min_offset=93, y_max_offset=84))
            robot.click(aiviro.CustomBox(aiviro.Text('Objednávky', element_index=1), x_min_offset=451, x_max_offset=373, y_min_offset=427, y_max_offset=415))
            robot.type_text('Dočasné')
            robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-414, x_max_offset=-557, y_min_offset=106, y_max_offset=79))
            robot.clear_text(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-282, x_max_offset=-422, y_min_offset=9, y_max_offset=-11))
            robot.type_text('Nová objednávka')
            robot.click(aiviro.CustomBox(aiviro.Button('Casto pouzivane'), x_min_offset=-416, x_max_offset=-556, y_min_offset=106, y_max_offset=80))
            robot.click(aiviro.Button('Ulozit'))
    # End section: Neuhrazené
    # End section: Login to eshop
    robot.click(aiviro.CustomBox(aiviro.Button('Exportovat'), x_min_offset=116, x_max_offset=36, y_min_offset=-43, y_max_offset=-70))
    robot.click(aiviro.Text('Odhlásit'))
    robot.key_shortcut(aiviro.key.LEFT_ALT.F4)
    return