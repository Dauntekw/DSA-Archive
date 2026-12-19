from .utilities import UI_SIZES, app, dm, mainScreen, Spacing
from .scrollingList import ScrollingList, ExpensesList, IncomeList
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText, MDButtonIcon
from kivymd.uix.label import MDLabel
from kivymd.uix.screen import MDScreen
from kivy.properties import ObjectProperty
from kivy.metrics import dp
from .theme import COLORS 

#Base class for screen viewing the list of a single type of transaction
#like Incomes or Expenses.
# !!Work in progress!! - (Daunte' 10/20)
class TransactionListScreen(MDScreen):
  accInfo = ObjectProperty(None, rebind=True)
  def __init__(self, _accInfo, _headerText, **kw):
    self.accInfo = _accInfo
    self.headerText = _headerText
    self.boxMain = None
    self.lblHeader = None
    self.lblTotal = None
    self.lstItems = None
    self.btnClose = None
    self.btnSortD = None
    self.btnSortA = None
    super().__init__(**kw)
    self.md_bg_color = COLORS["background"]
    

  def create_item_list(self):
    self.lstItems = ScrollingList()

  def create_content(self):
    self.boxMain = MDBoxLayout(
      orientation = 'vertical',
      padding= (dp(24), dp(20)),
      spacing=dp(16)
    )
    self.lblHeader = MDLabel(
      text=self.headerText,
      size_hint=(1, None),
      font_size="28sp",
      bold=True,
      theme_text_color="Custom",
      text_color=COLORS["primary"]
    )
    self.lblHeader.bind(
      texture_size=lambda *x: self.lblHeader.setter('height')(self.lblHeader, max(self.lblHeader.texture_size[1], UI_SIZES.LABEL_HEIGHT_MIN.value))
    )
    self.lblTotal = MDLabel(
      size_hint=(1, None),
      font_size="22sp",
      bold=True,
      theme_text_color="Custom",
      text_color=COLORS["primary"]
    )
    self.lblTotal.bind(
      texture_size=lambda *x: self.lblTotal.setter('height')(self.lblTotal, max(self.lblTotal.texture_size[1], UI_SIZES.LABEL_HEIGHT_MIN.value))
    )
    self.get_total()
    self.accInfo.bind(_total=self.get_total)
    
    self.btnClose = MDButton(
      MDButtonIcon(
        icon="arrow-left",
        theme_icon_color="Custom",
        icon_color=COLORS["white"]
      ),
      style="filled",
      theme_bg_color="Custom",
      md_bg_color=COLORS["primary"],
      theme_width="Custom",
      size_hint=(None, None),
      width=dp(56),
      height=dp(56)
    )

    self.btnSortD = MDButton(
      MDButtonText(
         text="Sort Descending",
         theme_text_color="Custom",
         text_color=COLORS["white"]
      ),
      style="filled",
      theme_bg_color="Custom",
      md_bg_color=COLORS["primary"],
      size_hint=(None, None),
      width=dp(170),
      height=dp(56)
    )
    self.btnSortA = MDButton(
      MDButtonText(
         text="Sort Ascending",
         theme_text_color="Custom",
         text_color=COLORS["white"]
      ),
      style="filled",
      theme_bg_color="Custom",
      md_bg_color=COLORS["primary"],
      theme_width="Custom",
      size_hint=(None, None),
      width=dp(170),
      height=dp(56)
    )
    self.boxButtons = MDBoxLayout(
      orientation="horizontal",
      adaptive_width=True,
      adaptive_height=True,
      spacing=dp(10),
      pos_hint={"center_x": 0.5}
    )
    self.boxButtons.add_widget(self.btnClose)
    self.boxButtons.add_widget(self.btnSortD)
    self.boxButtons.add_widget(self.btnSortA)
    self.create_item_list()
    self.boxMain.add_widget(self.lblHeader)
    self.boxMain.add_widget(self.lblTotal)
    self.boxMain.add_widget(self.lstItems)
    self.boxMain.add_widget(Spacing(height=UI_SIZES.PADDING.value))
    self.boxMain.add_widget(self.boxButtons)
    self.btnClose.bind(on_release=self.go_back)
    self.btnSortA.bind(on_release=self.sort_ascending)
    self.btnSortD.bind(on_release=self.sort_descending)
    self.add_widget(self.boxMain)

  def sort_descending(self, *args):
    self.lstItems.sort_items(self.lstItems.sort_descending)

  def sort_ascending(self, *args):
    self.lstItems.sort_items(self.lstItems.sort_ascending)

  def get_total(self, *args):
    self.lblTotal.text =f"${self.accInfo.get_total():,.2f}"
    
  def go_back(self, *args):
      pass

class ExpensesScreen(TransactionListScreen):
    def __init__(self, _app, _dm, _accInfo, _accountScreen, **kw):
        self.app = _app
        self.dm = _dm
        self.accountScreen = _accountScreen
        super().__init__(_accInfo, "Expenses", **kw)
        self.create_content()

    def create_item_list(self):
        self.lstItems = ExpensesList(self.app, self.dm, self.accInfo)

    def create_content(self):
        super().create_content()
        """ self.btnAddExpense = Button(
          text="Add Expense (+)",
          size_hint=(.85, None),
          height=UI_SIZES.BUTTON_HEIGHT.value,
          pos_hint={"center_x": .5, "center_y": .5}
          )
        self.btnAddExpense.bind(on_release=self.lstItems.open_popup)
        self.boxMain.add_widget(self.btnAddExpense, index=1) """

    def go_back(self, *args):
        self.app.sm.switch_to(self.accountScreen, direction='right')

    def create_expense(self, *args):
        pass

class IncomeScreen(TransactionListScreen):
    def __init__(self, _app, _dm, _accInfo, _accountScreen, **kw):
        self.app = _app
        self.dm = _dm
        self.accountScreen = _accountScreen
        super().__init__(_accInfo,"Income",**kw)
        self.create_content()

    def create_item_list(self):
        self.lstItems = IncomeList(self.app, self.dm, self.accInfo)

    def create_content(self):
        super().create_content()

    def go_back(self, instance):
        self.app.sm.switch_to(
            self.accountScreen,
            direction='right')
