import json
from kivy.event import EventDispatcher
from kivy.properties import NumericProperty, StringProperty, ObjectProperty, ListProperty
#region Options Class

#Base Class for containing other class' constructor paremeters as a dictionary.
class Options_Base:
  def __init__(self):
    self.params = dict()

#Class for containing Transaction class' constructor paremeters. Child of Options_Base
class Transaction_Options(Options_Base):
  def __init__(self, _category, _amount, _date):
    super().__init__()
    self.params["category"] = _category
    self.params["amount"] = _amount
    self.params["date"] = _date

#Class for containing Goal class' constructor paremeters. Child of Options_Base
class Goal_Options(Options_Base):
  def __init__(self, _name, _amount, _type, _date = "", _description = ""):
    super().__init__()
    self.params["name"] = _name
    self.params["type"] = _type
    self.params["amount"] = _amount
    self.params["date"] = _date
    self.params["description"] = _description

#endregion

#region Category Classes

#Class for categories used when sorting expenses and income items
class Transaction_Category(EventDispatcher):
  name = StringProperty('')
  def __init__(self, _name:str):
    self.name = _name

  def get_save_data(self):
    data = dict()
    data["name"] = self.name
    return data

#endregion

#region Transaction Class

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

  def get_amount(self):
    return self.amount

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

#endregion

#region Income Class

#Class for user defined list item that potentially increase the user's total budget
class Income(Transaction):
  def __init__(self, _options = None):
    super().__init__(_options)

#endregion

#region Expense Class

#Class for user defined list item that potentially decrease the user's total budget
class Expense(Transaction):
  def __init__(self, _options = None):
    super().__init__(_options)

#endregion

#region Goal Class

#Class for user defined budgeting goals.
class Goal:
  def __init__(self, _options:Goal_Options):
    self._name = _options.params["name"]
    self._type = _options.params["type"]
    self._description = _options.params["description"]
    self._amount = _options.params["amount"]
    self._date = _options.params["date"]

#endregion

#region Account Class

#Class containing lists of transactions (expenses and income), goals, and user defined categories
#Also contains total money which can be altered by user at any time
class Account(EventDispatcher):
  COUNT = 0
  _name = StringProperty('')
  _base = NumericProperty(0)
  _total = NumericProperty(0)
  _incomes = ListProperty([])
  _expenses = ListProperty([])
  _goals = ListProperty([])
  def __init__(self, name = ''):
    self._name = name
    self._base = 0
    self._total = 0
    self._incomes = []
    self._expenses = []
    self._goals = []
    self._userCategories = []
    self._id = self._name + '_' + str(Account.COUNT)
    Account.COUNT += 1

  def set_name(self, name):
    self._name = name

  def set_total(self, amount):
    self._base = amount
    self._total = amount

  def add_income(self, newIncome):
    self._incomes.append(newIncome)
    self._total += newIncome.get_amount()

  def add_expense(self, newExpense):
    self._expenses.append(newExpense)
    self._total -= newExpense.get_amount()

  def remove_income(self, index):
    if index > len(self._incomes):
      return
    self._total -= self._incomes[index].get_amount()
    self._incomes.pop(index)

  def remove_expense(self, index):
    if index > len(self._expenses):
      return
    self._total += self._expenses[index].get_amount()
    self._expenses.pop(index)

  def get_total(self):
    return self._total

  def get_base(self):
    return self._base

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

  def create_save_key(self):
    return self._id

  def get_save_data(self):
    data = dict()
    data["id"] = self._id
    data["name"] = self._name
    data["base"] = self._base
    data["incomes"] = self.get_income_save_data()
    data["expenses"] = self.get_expense_save_data()
    #data["goals"] = self.get_goal_save_data()
    return data

  def restore_save_data(self, _data):
    self._id = _data["id"]
    self._name = _data["name"]
    self._base = _data["base"]
    self.restore_income_save_data(_data["incomes"])
    self.restore_expense_save_data(_data["expenses"])


  #Sets properties to values stored in dictionary converted from JSON
  def load_data(self, _data):
    self._name = _data["name"]
    self._incomes = _data["transactions"]
    self._goals = _data["goals"]
    self._categories = _data["categories"]

#endregion

#region DataManager Class

#Management class responsible for handling serialization tasks (reading from and writing to data files)
class DataManager:
  def __init__(self):
    self._accounts = []

  def create_account(self, name):
    newAccount = Account(name)
    self._accounts.append(newAccount)
    

  def delete_account(self, index):
    self._accounts.pop(index)

  def load_account(self, _data):
    result = Account()
    result.load_data(_data)
    return result

  def get_accounts_JSON(self):
    data = dict()
    data["accounts"] = []
    for account in self._accounts:
      data["accounts"].append(account.get_save_data())
    return data

  def write_to_JSON(self):
    with open("accounts.sav", "w") as j:
      data = self.get_accounts_JSON()
      j.write(json.dumps(data, indent = 2, sort_keys=True))

  def read_account_JSON(self):
    with open("accounts.sav", "r") as j:
      data = json.load(j)
      print("LOAD SAVE DATA")
      print(data)
      for accounts in data["accounts"]:
        account = Account()
        account.restore_save_data(accounts)
        self._accounts.append(account)
    print("ACCOUNTS")
    print(self._accounts)
    return data

#endregion
