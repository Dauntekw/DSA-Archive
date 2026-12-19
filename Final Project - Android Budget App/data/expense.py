from .transaction import Transaction

#Class for user defined list item that potentially decrease the user's total budget
class Expense(Transaction):
  def __init__(self, _options = None):
    super().__init__(_options)