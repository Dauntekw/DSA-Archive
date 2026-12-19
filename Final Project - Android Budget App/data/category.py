from kivy.event import EventDispatcher
from kivy.properties import NumericProperty, StringProperty, ObjectProperty, ListProperty

#Class for categories used when sorting expenses and income items
class Transaction_Category(EventDispatcher):
  name = StringProperty('')
  def __init__(self, _name:str):
    self.name = _name

  def get_save_data(self):
    data = dict()
    data["name"] = self.name
    return data

defaultCategories = [
  Transaction_Category("Entertainment"),
  Transaction_Category("Bills"),
  Transaction_Category("Groceries"),
  Transaction_Category("Clothing"),
  Transaction_Category("Dining"),
  Transaction_Category("Travel"),
  Transaction_Category("Gift"),
  Transaction_Category("Salary"),
  Transaction_Category("Interest"),
  Transaction_Category("Reward"),
  Transaction_Category("Lottery"),
  Transaction_Category("Refund"),
  Transaction_Category("Payment"),
  Transaction_Category("Other")
]