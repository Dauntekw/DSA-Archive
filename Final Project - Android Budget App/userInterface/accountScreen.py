from .utilities import UI_SIZES, Spacing, app, dm, mainScreen
from data.options import Transaction_Options, Goal_Options
from data.goal import Goal
from .popUps import GoalPopup
from kivy.core.window import Window
from kivymd.uix.button import MDButton, MDButtonText, MDButtonIcon
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from userInterface.scrollingList import DisplayList
from kivymd.uix.label import MDLabel
from .theme import COLORS 
from kivy.metrics import dp 
from datetime import datetime
from kivymd.uix.anchorlayout import MDAnchorLayout
from kivymd.uix.progressindicator import MDLinearProgressIndicator

#Screen used for displaying individual Account details - (Daunte' 10/18)
class AccountScreen(MDScreen):
  def __init__(self, _app, _dm, _account, **kw):
    self.app = _app
    self.dm = _dm
    self.boxMain = None
    self.lblName = None
    self.btnAddIncome = None
    self.btnGoal = None
    self.btnBack = None
    self.lblTotal = None
    self.popGoal = None
    self.accInfo = _account
    super().__init__(**kw)
    self.create_content()
    self.populate_recent_activity()
    
  def on_pre_enter(self, *args):
    self.populate_recent_activity()
    self.get_total()

  #Creates all widgets used in the AccountScreen
  def create_content(self):
    self.md_bg_color = COLORS["background"]
    self.boxMain = MDBoxLayout(
      orientation='vertical',
      spacing = dp(5),
      padding = (dp(16), dp(8)),
      size_hint_y = 1,
      pos_hint={"top": 1}
    )

    self.lblName = MDLabel(
      text= self.accInfo._name,
      halign = "center",
      size_hint=(1, None),
      size=(200, UI_SIZES.LABEL_HEIGHT_MIN.value),
      height = dp(45)
      
    )

    #Income button
    self.btnAddIncome = MDButton(
      MDButtonText(
        text = "Add income"
      ),
      style = "filled",
      theme_bg_color = "Custom",
      md_bg_color = COLORS["primary"]
    )

    #switch screens to see income income info
    self.btnAddIncome.bind(
      on_release=self.open_income_screen)

    self.create_popup()

    self.btnGoal = MDButton(
      MDButtonText(
        text = "Set Goal"
      ),
      style = "filled",
      theme_bg_color = "Custom",
      md_bg_color = COLORS["primary"]
    )

    self.btnGoal.bind(on_release=self.open_popup)

    #Expense button
    self.btnAddExpense = MDButton(
      MDButtonText(
        text = "Add Expense"
      ),
      style = "filled",
      theme_bg_color = "Custom",
      md_bg_color = COLORS["primary"]
    )
    self.btnAddExpense.bind(
      on_release = self.open_expenses_screen
    )
    self.btnBack = MDButton(
      MDButtonIcon(
        icon = "arrow-left",
      ),
      style = "filled",
      theme_bg_color = "Custom",
      md_bg_color = COLORS["primary"]
    )
    self.btnBack.bind(on_release=self.menu_button)

    #Label total balance
    self.lblTotal = MDLabel(
      text= f"Total Balance: ${self.accInfo._total:.2f}",
      halign = "center",
      size_hint=(1, None),
      height = dp(50)
    )
    self.accInfo.bind(_total=self.get_total)
    

    #Montly Savings Goal section
    self.boxGoal = MDBoxLayout(
      orientation="vertical",
      spacing=dp(6),
      padding=dp(12),
      size_hint=(1, None),
      height=dp(0),
      opacity=0
    )

    self.lblGoalTitle = MDLabel(
      text="Monthly Savings Goal",
      halign="left",
      size_hint=(1, None),
      height=dp(30)
    )

    self.lblGoalDetails = MDLabel(
      text="",
      halign="left",
      size_hint=(1, None),
      height=dp(25)
    )

    self.lblGoalRemaining = MDLabel(
      text="",
      halign="left",
      size_hint=(1, None),
      height=dp(25)
    )

    self.goalProgressBar = MDLinearProgressIndicator(
      value = 0,
      max = 100
    )
    
    self.boxGoal.add_widget(self.lblGoalTitle)
    self.boxGoal.add_widget(self.lblGoalDetails)
    self.boxGoal.add_widget(self.lblGoalRemaining)
    self.boxGoal.add_widget(self.goalProgressBar)

    self.accInfo.bind(_goal=self.update_goal_display)
    self.update_goal_display()   
  #Organize income and expenses button
    self.boxTransactionButtons = MDAnchorLayout(
      anchor_x="center",
      size_hint =(1, None),
      height =dp(65)
    )
    self.buttonsContainer = MDBoxLayout(
      orientation="horizontal",
      spacing=dp(12),
      adaptive_width=True,
      pos_hint={"center_x": 0.5, "center_y": 0.5},
      height=dp(55)
    )

    self.btnAddIncome.size_hint_x = None
    self.btnAddExpense.size_hint_x = None

    self.btnAddIncome.width = dp(140)
    self.btnAddExpense.width = dp(140)

    self.buttonsContainer.add_widget(self.btnAddIncome)
    self.buttonsContainer.add_widget(self.btnAddExpense)
    self.buttonsContainer.add_widget(self.btnGoal)

    self.boxTransactionButtons.add_widget(self.buttonsContainer)

    
    self.boxRecentActivity = DisplayList(
    )
    self.lblRecent = MDLabel(
      text = "Recent Activity",
      size_hint = (1, None),
      height = dp(35),
      bold = True
    )
    self.boxMain.add_widget(self.btnBack)
    self.boxMain.add_widget(self.lblName)
    self.boxMain.add_widget(self.lblTotal)
    self.boxMain.add_widget(self.boxGoal)
    self.boxMain.add_widget(self.boxTransactionButtons)
    self.boxMain.add_widget(self.lblRecent)
    self.boxMain.add_widget(self.boxRecentActivity)
    

    super(AccountScreen, self).add_widget(self.boxMain)
  
  def create_popup(self):
    self.popGoal = GoalPopup(
      "Set Saving Goal", 
      size_hint=(.8, .8)
    )
    self.popGoal.disable_confirm()
    self.popGoal.set_confirm(self.set_goal)
    self.popGoal.set_amount_validation(self.amount_validation_goal)

  def amount_validation_goal(self, instance, text):
    if (len(text) > 0):
      self.popGoal.btnConfirm.disabled = False
    else:
      self.popGoal.btnConfirm.disabled = True

  def set_goal(self, instance):
    self.popGoal.get_text()
    goal = Goal(Goal_Options(self.popGoal.get_text()))
    self.accInfo.set_goal(goal)
    self.dm.write_to_JSON()
    self.popGoal.dismiss()

  def open_popup(self, instance):
    self.popGoal.open()

  def update_goal_display(self, *args):
    goal = self.accInfo.get_current_goal()

    if goal is not None:
      savings = self.accInfo.get_current_monthly_savings()
      progress = self.accInfo.get_goal_progress()
      self.goalProgressBar.value = min(progress, 100)
      remaining = self.accInfo.get_goal_remaining()

      self.lblGoalDetails.text = (
            f"${savings:.2f} saved of ${goal._amount:.2f} "
            f"({progress:.1f}%)"
        ) 
      self.lblGoalRemaining.text = (
            f"${remaining:.2f} remaining"
        )
      self.boxGoal.height = dp(100)
      self.boxGoal.opacity = 1

    else:
        self.boxGoal.height = dp(0)
        self.boxGoal.opacity = 0
      
  #Recent Activity list (Tatiana)
  def get_recent_transactions(self):
    transactions = []

    for income in self.accInfo._incomes:
      transactions.append((income, "Income"))
    for expense in self.accInfo._expenses:
      transactions.append((expense, "Expense"))
    def get_date(item):
      date = item[0].date
      try:
        return datetime.strptime(date, "%m-%d-%Y")
      except ValueError:
        return datetime.strptime(date, "%Y-%m-%d")
    transactions.sort(key=get_date, reverse=True)

    return transactions 

  #Fill recent Activity list 
  def populate_recent_activity(self):
    self.boxRecentActivity.clear_widgets()

    transactions = self.get_recent_transactions()[:5]
    if len(transactions) == 0:
        self.boxRecentActivity.add_widget(
            MDLabel(text="No transactions yet.", adaptive_size=True)
        )
        return
    
    for transaction, transaction_type in transactions: 
      row = MDBoxLayout(
        #Card appearance 
        orientation = 'horizontal',
        size_hint = (1, None),
        height = dp(UI_SIZES.BUTTON_HEIGHT.value),
        padding = dp(8)
      )
      lblInfo = MDLabel(
        text = f"{transaction.category.name}\n{transaction.date}",
        halign = "left",
        adaptive_size = True
      )
      if transaction_type == "Income":
        sign = "+"
      else:
        sign = "-"

      lblAmount = MDLabel(
        text = f"{sign}${transaction.amount:.2f}",
        halign="right",
        adaptive_size = True
      )
      boxRow = MDBoxLayout(
        orientation = 'horizontal',
        pos_hint = {'center_x': 0.5},
      )
      boxRow.add_widget(
        MDAnchorLayout(
          lblInfo,
          anchor_x = 'left'
        )
      )
      boxRow.add_widget(
        MDAnchorLayout(
          lblAmount,
          anchor_x = 'right'
        )
      )
      row.add_widget(boxRow)
      self.boxRecentActivity.add_widget(row)

  #Called by 'btnBack' to return to starting screen 'mainScreen'
  def menu_button(self, args):
    self.app.sm.switch_to(mainScreen[0], direction='right')
    print(self.app.sm.screens)

  def open_goal_popup(self, instance):
    pass

  def open_income_screen(self, instance):
    self.app.sm.switch_to(
      self.incomeScreen,
      direction='left'
    )

  def open_expenses_screen(self, instance):
    self.app.sm.switch_to(
      self.expensesScreen,
      direction = 'left'
    )

  def get_total(self, *args):
      self.lblTotal.text = f"Total Balance: ${self.accInfo.get_total():.2f}"
      self.update_goal_display()
"""   def add_income(self, amount_text, popup):
    try:
      amount = float(amount_text)

      options = Transaction_Options(
        "Income", "Income", amount, ""
      )
      income = Income(options)

      self.accInfo.add_income(income)

      self.lblTotal.text = (
        f"Total Balance: ${self.accInfo._total:.2f}")   

      popup.dismiss()
    except ValueError:
        print("Please enter a valid number") """
