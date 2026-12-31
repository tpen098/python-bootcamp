class NotEnoughMoneyError(Exception):
    pass


raise NotEnoughMoneyError("Only 250 left")
