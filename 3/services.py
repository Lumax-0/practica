class PostalService:
    @staticmethod
    def send(address, message):
        print(f"Sending to {address}: {message}")


class BankService:
    @staticmethod
    def transfer(bank_details, amount):
        print(f"Transferring {amount} to {bank_details}")


class Logger:
    @staticmethod
    def log(message):
        print(f"LOG: {message}")