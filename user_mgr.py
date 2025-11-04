import os
import json
from person import person_to_dict
from filehandling import readData

loc = os.environ["HOME"] + "\\Documents\\user_mgr"
os.chdir(loc)

filename = loc + "\\MOCK_DATA.csv" 

alldata = readData( filename )

print( json.dumps(alldata, default=person_to_dict, indent=4) )
