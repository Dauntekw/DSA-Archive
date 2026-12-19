from .options import Transaction_Options
from .category import Transaction_Category
from kivy.event import EventDispatcher
from kivy.properties import NumericProperty, StringProperty, ObjectProperty, ListProperty

#Parent class for user defined budget altering list item. Parent of Expense and Income
class Transaction(EventDispatcher):
  COUNT = 0
  category = ObjectProperty(None, rebind=True)
  amount = NumericProperty(0)
  date = StringProperty('')
  def __init__(self, _options = None):
    if _options:
      self.id = _options.params["category"].name + '_' + str(Transaction.COUNT)
      self.category = _options.params["category"]
      self.amount = _options.params["amount"]
      self.date = _options.params["date"]
    Transaction.COUNT += 1

  def set_amount(self, amt):
    self.amount = amt

  def get_amount(self):
    return self.amount

  def set_date(self, dte):
    self.date = dte

  def get_date(self):
    return self.date

  def set_category(self, ctg):
    self.category = ctg

  def get_category(self):
    return self.category

  def create_save_key(self):
    return str(self.id)

  def get_save_data(self):
    data = dict()
    data["id"] = self.id
    data["category"] = self.category.get_save_data()
    data["amount"] = self.get_amount()
    data["date"] = self.date
    return data

  def restore_save_data(self, _data):
    self.id = _data['id']
    category = Transaction_Category(_data["category"]["name"])
    self.category = category
    self.amount = _data["amount"]
    self.date = _data["date"]
