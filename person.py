class Person:
    def __init__( self, id, firstname, lastname, email, gender, ip ):
        self.id = id
        self.firstname = firstname
        self.lastname = lastname
        self.email = email
        self.gender = gender
        self.ip = ip
    def __str__( self ):
        return f"ID: {self.id} {self.firstname} {self.lastname} {self.email} {self.ip}"

def person_to_dict(obj):
    if isinstance(obj, Person):
        return obj.__dict__
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")
