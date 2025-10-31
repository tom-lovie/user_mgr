import os
import csv
import json

class Person:
    def __init__( self, id, firstname, lastname, email, gender, ip ):
        self.id = id
        self.firstname = firstname
        self.lastname = lastname
        self.email = email
        self.gender = gender
        self.ip = ip


def person_to_dict(obj):
    if isinstance(obj, Person):
        return obj.__dict__
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")

loc = os.environ["HOME"] + "\\Downloads"
os.chdir(loc)

alldata = []

with open(loc + "\\MOCK_DATA.csv", "r") as csvfile:
    reader = csv.reader(csvfile)
    header = next(reader)
    for row in reader:
        alldata.append(Person(row[0], row[1], row[2], row[3], row[4], row[5]))

 

print( json.dumps(alldata, default=person_to_dict, indent=4) )
