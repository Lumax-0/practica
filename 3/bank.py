class BankDetails:
    def __init__(self, bank_name, account, routing):
        self._bank_name = bank_name
        self._account = account
        self._routing = routing

    def format(self):
        return f"{self._bank_name} {self._account} ({self._routing})"

    def __eq__(self, other):
        return (
            isinstance(other, BankDetails) and
            self._bank_name == other._bank_name and
            self._account == other._account and
            self._routing == other._routing
        )

    def __hash__(self):
        return hash((self._bank_name, self._account, self._routing))

    def __str__(self):
        return self.format()