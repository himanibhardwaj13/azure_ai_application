class Hospital:
    def __init__(self, name, rating, distance_km, address):
        self.name = name
        self.rating = rating
        self.distance_km = distance_km
        self.address = address

    def to_dict(self):
        return {
            "name": self.name,
            "rating": self.rating,
            "distance_km": self.distance_km,
            "address": self.address
        }
