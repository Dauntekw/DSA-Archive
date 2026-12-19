from .transaction import Transaction

#Class for user defined list item that potentially increase the user's total budget
class Income(Transaction):
  def __init__(self, _options = None):
    super().__init__(_options)