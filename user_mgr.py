import os
import json
import argparse
from person import person_to_dict
from filehandling import readData

#college install python path
#import sys; print( sys.executable )
#c:\Users\000926368\AppData\Local\Programs\Python\Python310\python.exe

#not needed for running on command line
#loc = os.environ["HOME"] + "\\Documents\\user_mgr"
#os.chdir(loc)

filename = "MOCK_DATA.csv" 
alldata = readData( filename )

parser=argparse.ArgumentParser(
    description="Listing Arguments Example",
    prefix_chars='-'
    )
parser.add_argument('--version', action='version', version='%(prog)s 1.0')
parser.add_argument('--list', action='store_true', help="list all of the people in the CSV file")
parser.add_argument('--json', action='store_true', help="json all of the people in the CSV file")

args=parser.parse_args()

if( args.list == True ):
    for item in alldata:
        print(item)
    
if( args.json == True ):
    print( json.dumps(alldata, default=person_to_dict, indent=4) )
