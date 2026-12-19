from .category import *
from .transaction import *
from .goal import *
from .income import Income
from .expense import Expense
from kivy.event import EventDispatcher
from kivy.properties import NumericProperty, StringProperty, ObjectProperty, ListProperty
from datetime import datetime 

#Class containing lists of transactions (expenses and income), goals, and user defined categories
#Also contains total money which can be altered by user at any time
class Account(EventDispatcher):
  COUNT = 0
  _name = StringProperty('')
  _base = NumericProperty(0)
  _total = NumericProperty(0)
  _incomes = ListProperty([])
  _expenses = ListProperty([])
  _goal = ObjectProperty(None)
  def __init__(self, name = ''):
    self._name = name
    self._base = 0
    self._total = 0
    self._incomes = []
    self._expenses = []
    self._goal = None
    self._userCategories = []
    self._id = self._name + '_' + str(Account.COUNT)
    Account.COUNT += 1

  def set_name(self, name):
    self._name = name

  def set_total(self, amount):
    self._base = amount
    self._total = amount

  def set_goal(self, goal):
    self._goal = goal
    print(self._goal._amount)
    print(hasattr(self._goal, "is_current_month"))

  def get_goal(self):
    return self._goal

  def get_current_goal(self):
    if self._goal is not None:
        if self._goal.is_current_month():
            return self._goal
        else:
            return None
    else:
        return None

  def get_goal_progress(self):
    goal = self.get_current_goal()

    if goal is not None:
        savings = self.get_current_monthly_savings()
        progress = goal.get_progress(savings)

        return progress
    else:
        return 0

  def get_goal_remaining(self):
    goal = self.get_current_goal()

    if goal is not None:
        savings = self.get_current_monthly_savings()
        remaining = goal.get_difference(savings)

        if remaining > 0:
            return remaining
        else:
            return 0
    else:
        return 0

  def add_income(self, newIncome):
    self._incomes.append(newIncome)
    self._total += newIncome.get_amount()

  def add_expense(self, newExpense):
    self._expenses.append(newExpense)
    self._total -= newExpense.get_amount()
    

  def update_income(self, index, amount, date, category):
    print("PRE EDIT: $" + str(self._total) + " " 
      + self._incomes[index].get_category().name + " " 
      + self._incomes[index].get_date()
      )
    if amount:
      self._total -= self._incomes[index].get_amount()
      self._incomes[index].set_amount(amount)
      self._total += amount
    if date:
      self._incomes[index].set_date(date)
    if category:
      self._incomes[index].set_category(category)
    print("POST EDIT: $" + str(self._total) + " " 
      + self._incomes[index].get_category().name + " " 
      + self._incomes[index].get_date()
      )
    
  def update_expense(self, index, amount, date, category):
    print("PRE EDIT: $" + str(self._total) + " " 
      + self._expenses[index].get_category().name + " " 
      + self._expenses[index].get_date()
      )
    if amount:
      self._total += self._expenses[index].get_amount()
      self._expenses[index].set_amount(amount)
      self._total -= amount
    if date:
      self._expenses[index].set_date(date)
    if category:
      self._expenses[index].set_category(category)
    print("POST EDIT: $" + str(self._total) + " " 
      + self._expenses[index].get_category().name + " " 
      + self._expenses[index].get_date()
      )

  def remove_income(self, index):
    print(index, self._incomes)
    if index > len(self._incomes):
      return
    self._total -= self._incomes[index].get_amount()
    self._incomes.pop(index)

  def remove_expense(self, index):
    print(index, self._expenses)
    if index > len(self._expenses):
      return
    self._total += self._expenses[index].get_amount()
    self._expenses.pop(index)

  def get_total(self):
    return self._total

  def get_base(self):
    return self._base

  def get_goal(self):
    return self._goal
  
  def get_monthly_savings(self, month, year):
    monthly_income = 0
    monthly_expenses = 0

    for income in self._incomes:
        try:
            transaction_date = datetime.strptime(
                income.date, "%m-%d-%Y"
            )
        except ValueError:
            transaction_date = datetime.strptime(
                income.date, "%Y-%m-%d"
            )

        if transaction_date.month == month and transaction_date.year == year:
            monthly_income += income.get_amount()

    for expense in self._expenses:
        try:
            transaction_date = datetime.strptime(
                expense.date, "%m-%d-%Y"
            )
        except ValueError:
            transaction_date = datetime.strptime(
                expense.date, "%Y-%m-%d"
            )

        if transaction_date.month == month and transaction_date.year == year:
            monthly_expenses += expense.get_amount()

    monthly_savings = monthly_income - monthly_expenses

    return monthly_savings

  def get_current_monthly_savings(self):
    today = datetime.today()

    monthly_savings = self.get_monthly_savings(
      today.month,
      today.year
    )

    return monthly_savings

  def get_income_save_data(self):
    data = []
    key = ''
    for income in self._incomes:
      key = income.create_save_key()
      data.append(income.get_save_data())
    return data

  def restore_income_save_data(self, _data):
    for info in _data:
      income = Income()
      income.restore_save_data(info)
      self.add_income(income)

  def get_expense_save_data(self):
    data = []
    key = ''
    for expense in self._expenses:
      key = expense.create_save_key()
      data.append(expense.get_save_data())
    return data

  def restore_expense_save_data(self, _data):
    for info in _data:
      expense = Expense()
      expense.restore_save_data(info)
      self.add_expense(expense)

  def get_goal_save_data(self):
    data = dict()
    if self._goal:
       return self._goal.get_save_data()
    return data

  def restore_goal_save_data(self, _data):
    self._goal = Goal(Goal_Options(0))
    self._goal.restore_save_data(_data)

  def create_save_key(self):
    return self._id

  def get_save_data(self):
    data = dict()
    data["id"] = self._id
    data["name"] = self._name
    data["base"] = self._base
    data["incomes"] = self.get_income_save_data()
    data["expenses"] = self.get_expense_save_data()
    data["goal"] = self.get_goal_save_data()
    return data

  def restore_save_data(self, _data):
    self._id = _data["id"]
    self._name = _data["name"]
    self._base = _data["base"]
    self.restore_income_save_data(_data["incomes"])
    self.restore_expense_save_data(_data["expenses"])
    if "goal" in _data:
      if "amount" in _data["goal"]:
        self.restore_goal_save_data(_data["goal"])


  #Sets properties to values stored in dictionary converted from JSON
  def load_data(self, _data):
    self._name = _data["name"]
    self._incomes = _data["transactions"]
    self._goal = _data["goal"]
    self._categories = _data["categories"]