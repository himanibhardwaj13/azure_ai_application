class Hospital:
    def __init__(self, name, specialty, rating):
        self.name = name
        self.specialty = specialty
        self.rating = rating

    def to_dict(self):
        return {
            "name": self.name,
            "specialty": self.specialty,
            "rating": self.rating
        }
