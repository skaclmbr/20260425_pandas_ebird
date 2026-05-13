import pandas as pd
import json
import numpy as np
import geopandas as gpd
import ebd_functions

# loop through dict, save to mongodb
from itertools import islice

with open("./ebd/test.json", "r", encoding="utf-8-sig") as file:
    ebd = json.loads(file.read())
    


first2pairs = {k: ebd[k] for k in list(ebd)[:2]}

exit()

# breakpoint = 1000000
# start_chunk = 0
# for i in range(0,num_checklists):
#     if i % breakpoint == 0:
#         #send chunk to mongodb
#         data = take()

#         start_chunk = i