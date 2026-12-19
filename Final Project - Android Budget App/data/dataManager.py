import os
import json
from .account import Account
from kivy.app import App
from kivy.logger import Logger
from kivy.event import EventDispatcher
from kivy.properties import NumericProperty, StringProperty, ObjectProperty, ListProperty, BooleanProperty

#Management class responsible for handling serialization tasks (reading from and writing to data files)
class DataManager(EventDispatcher):
  triggerEdit = BooleanProperty(False)
  def __init__(self, **kwargs):
    super().__init__(**kwargs)
    self._accounts = []
    self.triggerEdit = False
    self._focusedTransaction = dict()
    self._focusedTransaction["widget"] = None
    self._focusedTransaction["transaction"] = None
    self._focusedTransaction["info"] = None

  def create_account(self, name):
    newAccount = Account(name)
    self._accounts.append(newAccount)
    

  def delete_account(self, index):
    self._accounts.pop(index)

  def load_account(self, _data):
    result = Account()
    result.load_data(_data)
    return result

  def get_save_path(self):
    return os.path.join(
      App.get_running_app().user_data_dir,
      "accounts.sav"
    )

  def get_accounts_JSON(self):
    data = dict()
    data["accounts"] = []
    for account in self._accounts:
      data["accounts"].append(account.get_save_data())
    return data

  def write_to_JSON(self):
    path = self.get_save_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w") as j:
      data = self.get_accounts_JSON()
      j.write(json.dumps(data, indent = 2))

  def read_account_JSON(self):
    path = self.get_save_path()
    print(path)
    if not os.path.exists(path):
      Logger.info("DataManager: no existing save file")
      return {"accounts": []}
    
    with open(path, "r") as j:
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