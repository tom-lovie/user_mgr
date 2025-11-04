from person import Person
import csv

def readData( datafile ):
    alldata = []

    with open( datafile, "r") as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        for row in reader:
            alldata.append(Person(row[0], row[1], row[2], row[3], row[4], row[5]))

    return( alldata )
 
