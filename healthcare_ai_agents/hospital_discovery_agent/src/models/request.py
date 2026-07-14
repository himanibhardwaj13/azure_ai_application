class DiscoveryRequest:
    def __init__(self, pincode=None, city=None, specialty=None):
        if not pincode and not city:
            raise ValueError("Either pincode or city must be provided.")
        self.pincode = pincode
        self.city = city
        self.specialty = specialty
