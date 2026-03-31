class Address:
    def __init__(self, address, city, zip_code, country):
        self._address = address
        self._city = city
        self._zip = zip_code
        self._country = country

    def format(self):
        return f"{self._address}, {self._city}, {self._zip}, {self._country}"

    def __eq__(self, other):
        return (
            isinstance(other, Address) and
            self._address == other._address and
            self._city == other._city and
            self._zip == other._zip and
            self._country == other._country
        )

    def __hash__(self):
        return hash((self._address, self._city, self._zip, self._country))

    def __str__(self):
        return self.format()