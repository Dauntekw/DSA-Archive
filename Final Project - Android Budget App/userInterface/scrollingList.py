from datetime import datetime
from .utilities import UI_SIZES, app, dm, quick_sort
from .popUps import TransactionPopup, EditTransactionPopup
from .listItemButton import ListItemButton, ExpenseButton, IncomeButton
from data.category import Transaction_Category
from data.options import Transaction_Options
from data.expense import Expense
from data.income import Income
from kivy.properties import ObjectProperty
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText, MDButtonIcon
from kivy.metrics import dp
from kivy.uix.widget import Widget
from .theme import COLORS

# New subclass of 'ScrollView' Kivy widget that already has a 'GridLayout'
# widget as a child element to the ScrollView. This seemed like a commonly used
# pattern of widgets to replicate a scrolling list of items, so this class can 
# be used whenever a list is needed. - (Daunte' 10/18)
class ScrollingList(MDScrollView):
  def __init__(self, **kwargs):
    super().__init__(**kwargs)
    self.gridItems = MDGridLayout(
      cols=1,
      adaptive_height=True,
      spacing=dp(14),
      padding=dp(4)
    )
    self.numItems = 0
    #This allows the list to be scrolled - it adjusts the height of the grid to fit all elements
    #self.gridItems.bind(minimum_height=self.gridItems.setter('height'))
    super().add_widget(self.gridItems) #Adds gridItems to the ScrollView instance (self)

  #Overloaded function to pass new widgets to the GridLayout (gridItems) instead of the ScrollView
  def add_widget(self, widget, *args, **kwargs):
    if (issubclass(type(widget), ListItemButton)):
      widget.set_data_index(self.numItems)
      print(str(widget.dataIndex))
      self.numItems += 1
    return self.gridItems.add_widget(widget, *args, **kwargs)

  #Overloaded function to remove widgets from the GridLayout (gridItems) instead of the ScrollView
  def remove_widget(self, widget, *args, **kwargs):
    if (issubclass(type(widget), ListItemButton)):
      self.numItems -= 1
      print(str(self.numItems))
    return self.gridItems.remove_widget(widget, *args, **kwargs)

  def clear_widgets(self, children=None):
    if children:
      for child in children:
        self.remove_widget(child)
    else:
      for child in self.gridItems.children:
        self.remove_widget(child)

  def sort_ascending(self, _a, _b):
    return 0

  def sort_descending(self, _a, _b):
    return 0

  def sort_items(self, comp):
    quick_sort(self.gridItems.children, 0, len(self.gridItems.children), comp)

class DisplayList(ScrollingList):
  def __init__(self, **kwargs):
    super().__init__(**kwargs)
    self.size_hint_x = 1


#Subclass of 'ScrollingList' for displaying Account objects that are added by the user
class AccountList(ScrollingList):
  def remove_widget(self, widget, *args, **kwargs):
    super().remove_widget(widget, *args, **kwargs)
    self.update_data_index()

  def swap_elements(self, _a, _b):
    temp = self.gridItems.children[_a]
    temp.set_data_index(_b - 1)
    self.gridItems.children[_a] = self.gridItems.children[_b]
    self.gridItems.children[_b] = temp
    self.gridItems.children[_a].set_data_index(_a - 1)

  def quick_sort_partition(self, _low, _high, _comp):
    end = _high - 1
    pivot = self.gridItems.children[end]

    i = _low

    for j in range(_low, end):
      if (_comp(self.gridItems.children[j], pivot)):
        self.swap_elements(i, j)
        i += 1

    self.swap_elements(i, end)
    return i

  def quick_sort(self, _low, _high, _comp):
    if (_low >= _high):
      return
    pivot = self.quick_sort_partition(_low, _high, _comp)
    self.quick_sort(_low, pivot, _comp)
    self.quick_sort(pivot + 1, _high, _comp)

  def sort_ascending(self, _a, _b):
    return _a.accId <= _b.accId

  def sort_descending(self, _a, _b):
    return _a.accId >= _b.accId

  def sort_items(self, comp):
    self.quick_sort(1, len(self.gridItems.children), comp)

  def update_data_index(self):
    if (len(self.gridItems.children) == 1):
      return
    if (len(self.gridItems.children) == 2):
      self.gridItems.children[1].set_data_index(0)
      return
    for i in range(1, len(self.gridItems.children)):
      self.gridItems.children[i].set_data_index(i - 1)


#Subclass of 'ScrollingList' for displaying Transaction objects that are added to Accounts by the user
class TransactionList(ScrollingList):
  accInfo = ObjectProperty(None, rebind=True)
  def __init__(self, _app, _dm, _account, **kwargs):
      self.app = _app
      self.dm = _dm
      self.accInfo = _account
      self.btnAdd = None
      self.popCreate = None
      self.popEdit = None
      super().__init__(**kwargs)
      self.init_items()

  def init_items(self):
    self.btnAdd = MDButton(
      MDButtonText(text="+")
    )
    self.btnAdd.bind(on_release=self.add_item)
    self.add_widget(self.btnAdd)

  def remove_widget(self, widget, *args, **kwargs):
    super().remove_widget(widget, *args, **kwargs)
    self.update_data_index()

  def add_item(self, _newItem):
    button = ListItemButton(_newItem.name)
    self.add_widget(button)

  def remove_item(self, _index):
    if (_index >= 0 and _index < len(self.gridItems.children)):
      self.remove_widget(self.gridItems.children[_index])
      self.update_data_index()

  def swap_elements(self, _a, _b):
    temp = self.gridItems.children[_a]
    temp.set_data_index(_b - 1)
    self.gridItems.children[_a] = self.gridItems.children[_b]
    self.gridItems.children[_b] = temp
    self.gridItems.children[_a].set_data_index(_a - 1)

  def quick_sort_partition(self, _low, _high, _comp):
    end = _high - 1
    pivot = self.gridItems.children[end]

    i = _low

    for j in range(_low, end):
      if (_comp(self.gridItems.children[j], pivot)):
        self.swap_elements(i, j)
        i += 1

    self.swap_elements(i, end)
    return i

  def quick_sort(self, _low, _high, _comp):
    if (_low >= _high):
      return
    pivot = self.quick_sort_partition(_low, _high, _comp)
    self.quick_sort(_low, pivot, _comp)
    self.quick_sort(pivot + 1, _high, _comp)

  def sort_ascending(self, _a, _b):
    return (_a.get_amount() - _b.get_amount()) >= 0

  def sort_descending(self, _a, _b):
    return (_a.get_amount() - _b.get_amount()) <= 0

  def sort_items(self, comp):
    self.quick_sort(1, len(self.gridItems.children), comp)

  def update_data_index(self):
    if (len(self.gridItems.children) == 1):
      return
    if (len(self.gridItems.children) == 2):
      self.gridItems.children[1].set_data_index(0)
      return
    for i in range(1, len(self.gridItems.children)):
      self.gridItems.children[i].set_data_index(i - 1)




#Subclass of 'TransactionList' for displaying 'Expense' objects
#Todo finished - (Daunte' 10/31)
class ExpensesList(TransactionList):
  def create_popup(self):
    self.popCreate = TransactionPopup(
      "Create a new Expense", 
      size_hint=(.8, .8)
    )
    self.popCreate.disable_confirm()
    self.popCreate.set_confirm(self.add_item)
    self.popCreate.set_amount_validation(self.amount_validation_create)
    self.popCreate.set_date_validation(self.date_validation_create)
    self.popCreate.set_category_validation(self.category_validation_create)

    self.dm.bind(triggerEdit=self.open_edit)
    self.popEdit = EditTransactionPopup(
      "Edit Expense",
      self.dm,
      size_hint=(.8, .8)
    )
    self.popEdit.disable_confirm()
    self.popEdit.set_confirm(self.edit_item)
    self.popEdit.set_amount_validation(self.amount_validation_edit)
    self.popEdit.set_date_validation(self.date_validation_edit)
    self.popEdit.set_category_validation(self.category_validation_edit)

  def amount_validation_create(self, instance, text):
    if (len(text) > 0):
      self.popCreate.btnConfirm.disabled = False
    else:
      self.popCreate.btnConfirm.disabled = True

  def date_validation_create(self, instance, text):
    format = "%m-%d-%Y"
    try:
      if (len(text) > 0 and bool(datetime.strptime(text, format))):
        self.popCreate.btnConfirm.disabled = False
      else:
        self.popCreate.btnConfirm.disabled = True
    except ValueError:
      self.popCreate.btnConfirm.disabled = True

  def category_validation_create(self, instance, *temp):
    self.popCreate.btnConfirm.disabled = bool(self.popCreate.categoryName == "")

  def category_validation_edit(self, instance, *temp):
    self.popEdit.btnConfirm.disabled = bool(self.popEdit.categoryName == "")

  def amount_validation_edit(self, instance, text):
      if (len(text) > 0):
        self.popEdit.btnConfirm.disabled = False
      else:
        self.popEdit.btnConfirm.disabled = True
  
  def date_validation_edit(self, instance, text):
    format = "%m-%d-%Y"
    try:
      if (len(text) > 0 and bool(datetime.strptime(text, format))):
        self.popEdit.btnConfirm.disabled = False
      else:
        self.popEdit.btnConfirm.disabled = True
    except ValueError:
      self.popEdit.btnConfirm.disabled = True

  def init_items(self):
    for expense in self.accInfo._expenses:
      button = ExpenseButton(self.app, self.dm, self.accInfo, _text=expense.category.name)
      button.set_amount(expense.get_amount())
      super(ExpensesList, self).add_widget(button)
    
    self.btnAdd = MDButton(
      MDButtonIcon(
        icon="plus",
        theme_icon_color="Custom",
        icon_color=COLORS["white"]
      ),

      MDButtonText(
        text="Create Expense",
        theme_text_color="Custom",
        text_color=COLORS["white"]
      ),
      style="filled",
      theme_bg_color="Custom",
      md_bg_color=COLORS["primary"],
      theme_width="Custom",
      size_hint=(None, None),
      width=dp(240),
      height=dp(56),
      radius=[dp(12)]
    )
    self.boxAdd = MDBoxLayout(
      orientation="horizontal",
      size_hint=(1, None),
      height=dp(76),
      padding=(dp(8), dp(10)),
      spacing=dp(12)
    )

    self.boxAdd.add_widget(Widget())
    self.boxAdd.add_widget(self.btnAdd)
    self.boxAdd.add_widget(Widget())

    self.btnAdd.bind(on_release=self.open_popup)
    self.add_widget(self.boxAdd)
    self.create_popup()
      

  def open_popup(self, instance):
    self.popCreate.clear_text()
    self.popCreate.disable_confirm()
    self.popCreate.open()

  def open_edit(self, instance, temp):
    if (self.dm.triggerEdit):
      self.popEdit.set_content()
      self.popEdit.open()
      self.dm.triggerEdit = False

  def add_item(self, instance):
    newExpense = self.create_expense(instance)
    button = ExpenseButton(self.app, self.dm, self.accInfo, _text=newExpense.category.name)
    button.set_amount(newExpense.get_amount())
    self.add_widget(button, len(self.gridItems.children))
    self.popCreate.dismiss()

  def edit_item(self, instance):
    index = self.dm._focusedTransaction["transaction"]
    amount = self.popEdit.get_amount()
    date = self.popEdit.get_date()
    category = Transaction_Category(self.popEdit.get_category())
    self.accInfo.update_expense(index, amount, date, category)
    self.dm._focusedTransaction["widget"].set_title_text(category.name)
    self.dm._focusedTransaction["widget"].set_amount(amount)
    self.dm.write_to_JSON()
    self.popEdit.dismiss()

  def create_expense(self, instance):
    newExpense = Expense(
      Transaction_Options(
        Transaction_Category(self.popCreate.get_category()),
        self.popCreate.get_amount(),
        self.popCreate.get_date()
      )
    )
    self.accInfo.add_expense(newExpense)
    print(self.accInfo.get_total())
    self.dm.write_to_JSON()
    return newExpense

  def sort_items(self, comp):
    quick_sort(self.accInfo._expenses, 0, len(self.accInfo._expenses), comp)
    super().sort_items(comp)

#Subclass of 'TransactionList' for displaying 'Income' objects
#TODO: 1.replace Button widget with IncomeButton once its been properly defined
#      2.override 'add_item' and 'remove_item' inherited functions to also add and remove Incomes from
#        their parent Account
#      3.create PopUp window that asks user to provide details when creating a new Income object 
class IncomeList(TransactionList):
  def create_popup(self):
    self.popCreate = TransactionPopup(
      title="Create a new Income",
      size_hint=(.8, .8)
    )
    self.popCreate.disable_confirm()
    self.popCreate.set_confirm(self.add_item)
    self.popCreate.set_amount_validation(self.amount_validation_create)
    self.popCreate.set_date_validation(self.date_validation_create)
    self.popCreate.set_category_validation(self.category_validation_create)

    self.dm.bind(triggerEdit=self.open_edit)
    self.popEdit = EditTransactionPopup(
      "Edit Income",
      self.dm,
      size_hint=(.8, .8)
    )
    self.popEdit.disable_confirm()
    self.popEdit.set_confirm(self.edit_item)
    self.popEdit.set_amount_validation(self.amount_validation_edit)
    self.popEdit.set_date_validation(self.date_validation_edit)
    self.popEdit.set_category_validation(self.category_validation_edit)
  
  def amount_validation_create(self, instance, text):
    if len(text) > 0:
      self.popCreate.btnConfirm.disabled = False
    else:
      self.popCreate.btnConfirm.disabled = True
  
  def date_validation_create(self, instance, text):
    format = "%m-%d-%Y"
    try:
      if (len(text) > 0 and bool(datetime.strptime(text, format))):
        self.popCreate.btnConfirm.disabled = False
      else:
        self.popCreate.btnConfirm.disabled = True
    except ValueError:
      self.popCreate.btnConfirm.disabled = True

  def category_validation_create(self, instance, *temp):
    self.popCreate.btnConfirm.disabled = bool(self.popCreate.categoryName == "")

  def category_validation_edit(self, instance, *temp):
    self.popEdit.btnConfirm.disabled = bool(self.popEdit.categoryName == "")

  def amount_validation_edit(self, instance, text):
    if (len(text) > 0):
      self.popEdit.btnConfirm.disabled = False
    else:
      self.popEdit.btnConfirm.disabled = True
    
  def date_validation_edit(self, instance, text):
    format = "%m-%d-%Y"
    try:
      if (len(text) > 0 and bool(datetime.strptime(text, format))):
        self.popEdit.btnConfirm.disabled = False
      else:
        self.popEdit.btnConfirm.disabled = True
    except ValueError:
      self.popEdit.btnConfirm.disabled = True
  
  def init_items(self):
    for income in self.accInfo._incomes:
      button = IncomeButton(self.app, self.dm, self.accInfo, _text=income.category.name)
      button.set_amount(income.get_amount())
      super(IncomeList, self).add_widget(button)

    self.btnAdd = MDButton(
      MDButtonIcon(
        icon="plus",
        theme_icon_color="Custom",
        icon_color=COLORS["white"]
      ),

      MDButtonText(
        text="Create Income",
        theme_text_color="Custom",
        text_color=COLORS["white"]
      ),
      style="filled",
      theme_bg_color="Custom",
      md_bg_color=COLORS["primary"],
      theme_width="Custom",
      size_hint=(None, None),
      width=dp(240),
      height=dp(56),
      radius=[dp(12)]
    )
    self.boxAdd = MDBoxLayout(
      orientation="horizontal",
      size_hint=(1, None),
      height=dp(76),
      padding=(dp(8), dp(10)),
      spacing=dp(12)
    )

    self.boxAdd.add_widget(Widget())
    self.boxAdd.add_widget(self.btnAdd)
    self.boxAdd.add_widget(Widget())

    self.btnAdd.bind(on_release=self.open_popup)
    self.add_widget(self.boxAdd)
    self.create_popup()

  def open_popup(self, instance):
    self.popCreate.clear_text()
    self.popCreate.disable_confirm()
    self.popCreate.open()

  def open_edit(self, instance, temp):
    if (self.dm.triggerEdit):
      self.popEdit.set_content()
      self.popEdit.open()
      self.dm.triggerEdit = False

  def add_item(self, instance):
    newIncome = self.create_income(instance)
    button = IncomeButton(self.app, self.dm, self.accInfo, _text=newIncome.category.name)
    button.set_amount(newIncome.get_amount())
    self.add_widget(button, len(self.gridItems.children))
    self.popCreate.dismiss()

  def edit_item(self, instance):
    index = self.dm._focusedTransaction["transaction"]
    amount = self.popEdit.get_amount()
    date = self.popEdit.get_date()
    category = Transaction_Category(self.popEdit.get_category())
    self.accInfo.update_income(index, amount, date, category)
    self.dm._focusedTransaction["widget"].set_title_text(category.name)
    self.dm._focusedTransaction["widget"].set_amount(amount)
    self.dm.write_to_JSON()
    self.popEdit.dismiss()

  def create_income(self, instance):
    newIncome = Income(
      Transaction_Options(
        Transaction_Category(self.popCreate.get_category()),
        self.popCreate.get_amount(),
        self.popCreate.get_date()
      )
    )
    self.accInfo.add_income(newIncome)
    print(self.accInfo.get_total())
    self.dm.write_to_JSON()
    return newIncome

  def sort_items(self, comp):
    quick_sort(self.accInfo._incomes, 0, len(self.accInfo._incomes), comp)
    super().sort_items(comp)
