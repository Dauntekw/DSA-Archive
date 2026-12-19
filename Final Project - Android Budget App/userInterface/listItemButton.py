from .utilities import accountScreens, UI_SIZES, dm, app
from kivymd.uix.card import MDCard
from kivymd.uix.relativelayout import MDRelativeLayout
from kivymd.uix.button import MDButton, MDButtonText, MDIconButton
from kivymd.uix.label import MDLabel
from kivy.metrics import dp 
from .theme import COLORS


class ListItemButton(MDCard):
  COUNT = 0 #Static class counter that increases when a new ListItemButton is created. Used for making unique IDs of class objects
  def __init__(self, _app, _text=""):
    self.app = _app
    self.dataIndex = 0
    super().__init__(orientation='horizontal')
    self.instanceId = "_lib" + _text + str(ListItemButton.COUNT)
    ListItemButton.COUNT += 1

    #Card appearance 
    self.style = "elevated"
    self.md_bg_color = COLORS["white"]
    self.radius = [dp(16)]
    self.size_hint = (1, None)
    self.height = dp(UI_SIZES.BUTTON_HEIGHT.value)
    self.padding = (dp(18), dp(10))
    self.spacing = dp(12)

    #Account name 
    self.lblTitle = MDLabel(
          text=_text,
          halign="left",
          valign="center",
          size_hint_x=1,
          font_size="16sp",
          bold=True,
          theme_text_color="Custom",
          text_color=COLORS["primary"]
        )

    #Delete button 
    self.btnOptions = MDIconButton(
            icon="trash-can-outline",
            theme_icon_color="Custom",
            icon_color=COLORS["secondary"],
            size_hint=(None, None),
            size=(dp(44), dp(44))
        )

    self.add_widget(self.lblTitle)
    self.add_widget(self.btnOptions)


    self.bind(on_release=self.open)
    self.btnOptions.bind(on_release=self.remove)

  def set_title_text(self, text):
    self.lblTitle.text = text

  #Makes sure all child widgets are removed before removing self from parent's list of child widgets
  def clear_self(self):
    self.clear_widgets()
    self.parent.remove_widget(self)

  #Base function to be added to by sub classes via the 'super()' function
  def remove(self, args):
    self.clear_self()

  def set_data_index(self, _index):
    self.dataIndex = _index

  #Empty function to be overloaded by sub classes
  def open(self, args):
    pass

#Subclass of 'ListItemButton' used for accessing or deleting Accounts in the 
# list of available Accounts.
#(EDITED Daunte' 10/20)
class AccountButton(ListItemButton):
  def __init__(self, _app, _dm, _text=""):
    self.dm = _dm
    self.accId = "acB_" + _text
    self.accName = _text
    self.lblDate = None
    super().__init__(_app, _text)

  #Makes sure all child widgets are removed before removing self from parent's list of child widgets
  def clear_self(self):
    super().clear_self()
    print(dm._accounts)

  #Traverses parent widget's list of children until 'self' is found via matching accId
  #Then deletes both the Account stored at the same index and self via 'clear_self' function
  def remove(self, args):
    dm.delete_account(self.dataIndex)
    dm.write_to_JSON()
    super().remove(args)

  #Traverses list of saved account screens until matching one is found
  #Then switches to found Screen via saved 'ScreenManager' object's switch_to function
  def open(self, args):
    self.app.sm.switch_to(accountScreens[self.dataIndex], direction='left')
    print(self.app.sm.screens)

#Subclass of 'ListItemButton' used for accessing or deleting Transaction objects stored
#in an Account. Base class for IncomeButton and ExpenseButton
#(Daunte' 10/20)
class TransactionButton(ListItemButton):
  def __init__(self, _app, _dm, _accInfo, _text=""):
    self.dm = _dm
    self.accInfo = _accInfo
    self.tsnId = "tsn_" + _text
    self.tsnName = _text
    self.lblDate = None
    self.lblCategory = None
    self.amount = None
    super().__init__(_app, _text)

  def set_amount(self, _amount):
    self.amount = _amount

  def get_amount(self):
    return self.amount

  

class ExpenseButton(TransactionButton):
  #Traverses parent widget's list of children until 'self' is found via matching accId
  #Then sets the DataManager's focused transaction reference to object at found index
  def open(self, args):
    print(str(self.dataIndex))
    self.dm._focusedTransaction["transaction"] = self.dataIndex
    self.dm._focusedTransaction["info"] = self.accInfo._expenses[self.dataIndex]
    self.dm._focusedTransaction["widget"] = self
    self.dm.triggerEdit = True

  #Traverses parent widget's list of children until 'self' is found via matching accId
  #Then deletes both the Account stored at the same index and self via 'clear_self' function
  def remove(self, args):
    print(self.dataIndex)
    self.accInfo.remove_expense(self.dataIndex)
    print(self.accInfo.get_total())
    dm.write_to_JSON()
    super().remove(args)

class IncomeButton(TransactionButton):

  #Traverses parent widget's list of children until 'self' is found via matching accId
  #Then sets the DataManager's focused transaction reference to object at found index
  def open(self, args):
    print(str(self.dataIndex))
    self.dm._focusedTransaction["transaction"] = self.dataIndex
    self.dm._focusedTransaction["info"] = self.accInfo._incomes[self.dataIndex]
    self.dm._focusedTransaction["widget"] = self
    self.dm.triggerEdit = True

  def remove(self, args):
    print(self.dataIndex)
    self.accInfo.remove_income(self.dataIndex)
    print(self.accInfo.get_total())
    dm.write_to_JSON()
    super().remove(args)
