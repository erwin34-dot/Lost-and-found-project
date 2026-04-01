from datetime import datetime
        
class Item:
    STATUSES = ["missing", "found"]

    def __init__(self, location, item, colour, description, user):
        self.location = location
        self.item = item
        self.colour = colour
        self.desc = description
        self.status = 0
        self.reportedBy = user
        self.date = datetime.now()

    def found(self):
        self.status = 1

    def getLocation(self):
        return self.location
    
    def getDateStr(self):
        return formatDate(self.date.date())

    def getDate(self):
        return self.date

    def getTimeStr(self):
        return self.date.strftime("%I:%M:%S %p")
        
    def getTime(self):
        return self.date.time()
    
    def __str__(self):
        return (
            f"=== ITEM LOG ===\n"
            f"Item         : {self.item}\n"
            f"Colour       : {self.colour}\n"
            f"Location     : {self.location}\n"
            f"Reported On  : {self.getDateStr()}\n"
            f"Reported By  : {self.reportedBy}\n"
            f"Status       : {self.STATUSES[self.status].upper()}"
        )

    def to_dict(self):
        return {
            "item": self.item,
            "colour": self.colour,
            "location": self.location,
            "description": self.desc,
            "status": self.status,
            "reportedBy": self.reportedBy,
            "reportedOn": self.date.isoformat()
        }

def formatDate(date):
    day = date.day
    month = date.month
    year = date.year
    return f"{day}/{month}/{year}"