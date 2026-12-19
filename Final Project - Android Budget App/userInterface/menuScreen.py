from .utilities import *
from .popUps import AccountPopup
from .listItemButton import AccountButton
from .accountScreen import AccountScreen
from .transactionListScreen import IncomeScreen, ExpensesScreen
from kivymd.uix.screen import MDScreen
from .theme import COLORS 

#Starting screen that allows Accounts to be created and deleted. - (Daunte' 10/18)
class MenuScreen(MDScreen):
    def __init__(self, _app, _dm, **kw):
      super().__init__(**kw)
      self.dm = _dm
      self.app = _app
      self.popAccounts = None #used to reference Account Name popup after its created
      self.init_popup()
      self.md_bg_color = COLORS["background"]

    def init_popup(self):
      self.popAccounts = AccountPopup("Create a new Budget", (.8, .35))
      self.popAccounts.set_text_validation(self.validate_name)
      self.popAccounts.set_confirm(self.add_account)

    #Overloaded function to add items to gridAccounts widget defined in 'testApp.kv'
    #Could be changed to a 'ScrollingList' widget instead - (Daunte' 10/18)
    def add_widget(self, *args, **kwargs):
      if 'gridAccounts' in self.ids:
        return self.ids.gridAccounts.add_widget(*args, **kwargs)
      return super(MenuScreen, self).add_widget(*args, **kwargs)

    #Used in PopUp widget when entering a new Account name.
    #Disables the submit button if the name is empty, otherwise enables the button
    def validate_name(self, instance, value):
      if self.popAccounts.get_text() == "":
        self.popAccounts.disable_confirm()
      else:
         self.popAccounts.enable_confirm()
      return self.popAccounts.btnConfirm.disabled

    #Opens the PopUp widget and clears name text entry
    def create_popup(self):
      self.popAccounts.clear_text()
      self.popAccounts.open()

    #Hides the PopUp widget
    def hide_popup(self):
      self.popAccounts.dismiss()

    #Used by the PopUp widget. Creates a new Account inside DataManager (dm) alongside a new AccountScreen
    #For the same account, and adds an AccountButton to the list. - (Daunte' 10/18)
    def add_account(self, kwargs):
      self.dm.create_account(self.popAccounts.txtName.text)
      newAcc = self.dm._accounts[len(self.dm._accounts) - 1]
      newAccountScreen = AccountScreen(
        self.app,
        self.dm,
        newAcc,
        name="screen_" + newAcc._name
      )
      newIncomeScreen= IncomeScreen(
        self.app,
        self.dm,
        newAcc,
        newAccountScreen,
        name="income_" + newAcc._name
      )
      newExpensesScreen = ExpensesScreen(
        self.app,
        self.dm,
        newAcc,
        newAccountScreen,
        name = "expenses_" + newAcc._name
      )

      newAccountScreen.incomeScreen = newIncomeScreen
      newAccountScreen.expensesScreen = newExpensesScreen
      accountScreens.append(newAccountScreen)
      self.app.sm.add_widget(newAccountScreen)
      self.app.sm.add_widget(newIncomeScreen)
      self.app.sm.add_widget(newExpensesScreen)
      self.add_widget(AccountButton(self.app, self.dm, _text=newAcc._name))
      dm.write_to_JSON()
      self.hide_popup()

    def populate_account_data(self):
      for account in self.dm._accounts:
        newAccountScreen = AccountScreen(
          self.app,
          self.dm,
          account,
          name="screen_" + account._name
        )
        newIncomeScreen= IncomeScreen(
          self.app,
          self.dm,
          account,
          newAccountScreen,
          name="income_" + account._name
        )
        newExpensesScreen = ExpensesScreen(
          self.app,
          self.dm,
          account,
          newAccountScreen,
          name = "expenses_" + account._name
        )
  
        newAccountScreen.incomeScreen = newIncomeScreen
        newAccountScreen.expensesScreen = newExpensesScreen
        accountScreens.append(newAccountScreen)
        self.app.sm.add_widget(newAccountScreen)
        self.app.sm.add_widget(newIncomeScreen)
        self.app.sm.add_widget(newExpensesScreen)
        self.add_widget(AccountButton(self.app, self.dm, _text=account._name))