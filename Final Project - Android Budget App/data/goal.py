from .options import Goal_Options
from datetime import date

#Class for user defined budgeting goals.
class Goal:
  def __init__(self, _options:Goal_Options, month=None, year=None):
    self._amount = float(_options.params["amount"])

    today = date.today()
    if month is None:
      self._month = today.month
    else:
      self._month = month 

    if year is None:
      self._year = today.year
    else:
      self._year =  year

    self._saved_amount = 0.0

  def get_difference(self, total):
    self._saved_amount = self._amount - total
    return self._saved_amount

  def is_met(self, total):
    return self.get_difference(total) <= 0

  def get_progress(self, total):
    if self._amount <= 0:
      return 0
    else: 
      progress = (total / self._amount) * 100
      return max(0, progress)

  def is_current_month(self):
    today = date.today()

    if self._month == today.month and self._year == today.year:
      return True
    else: 
      return False

  def get_save_data(self):
    data = dict()
    data["amount"] = self._amount
    data["month"] = self._month
    data["year"] = self._year
    data["savedAmount"] = self._saved_amount
    return data

  def restore_save_data(self, data):
    self._amount = float(data["amount"])
    self._month = data["month"]
    self._year = data["year"]
    self._saved_amount = data["savedAmount"]
  