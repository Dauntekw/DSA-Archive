from datetime import datetime
from .utilities import Spacing
from .inputs import AmountInput
from data.category import defaultCategories
from kivy.metrics import dp
from kivy.uix.label import Label
from kivymd.uix.label import MDLabel
from kivymd.uix.button import (
  MDButton, 
  MDButtonText, 
  MDIconButton
)
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.stacklayout import MDStackLayout
from kivymd.uix.textfield import (
  MDTextField,
  MDTextFieldHintText,
  MDTextFieldLeadingIcon,
  MDTextFieldHelperText,
  MDTextFieldTrailingIcon
)
from kivy.uix.spinner import Spinner
from kivymd.uix.chip import MDChip, MDChipText
from kivy.uix.popup import Popup
from kivymd.uix.dialog import (
  MDDialog, 
  MDDialogContentContainer, 
  MDDialogButtonContainer, 
  MDDialogIcon, 
  MDDialogHeadlineText, 
  MDDialogSupportingText
)
from kivymd.uix.pickers import MDDockedDatePicker, MDModalInputDatePicker
from kivymd.uix.divider import MDDivider
from kivymd.uix.widget import MDWidget
from kivy.properties import StringProperty

class TextDialog(MDDialog):
  def __init__(self, *args, **kwargs):
    self.lblHeader = MDDialogHeadlineText()
    self.lblSupport = MDDialogSupportingText()
    self.cntContent = MDDialogContentContainer(orientation="vertical")
    self.icnIcon = MDDialogIcon()
    self.cntButtons = MDDialogButtonContainer(MDWidget())
    super().__init__(*args, **kwargs)
    self.spacing = 8
    self.init_content()

  def init_content(self):
    self.add_widget(self.icnIcon)
    self.add_widget(self.lblHeader)
    self.add_widget(self.lblSupport)
    self.cntContent.add_widget(MDDivider())
    self.add_widget(self.cntContent)
    self.add_widget(self.cntButtons)

  def set_headline_text(self, _text):
    self.lblHeader.text = _text

  def set_icon(self, _icon):
    self.icnIcon.icon = _icon

  def set_support_text(self, _text):
    self.lblSupport.text = _text

  def set_buttons(self, buttons):
    for button in buttons:
      self.cntButtons.add_widget(button)

  def add_content_item(self, item):
    self.cntContent.add_widget(item)

#Popup class used for creating a new Account/Budget on the starting screen - (Daunte' 10/24)
class AccountPopup(TextDialog):
  def __init__(self, title, size_hint = (None, None), supportText="", icon="pencil-outline"):
    self.txtName = None
    self.btnConfirm = None
    super().__init__()
    self.set_headline_text(title)
    self.set_support_text(supportText)
    self.set_icon(icon)
    self.create_content()

  #Create the ui elements displayed inside the popup
  def create_content(self):
    self.txtName = MDTextField(
          size_hint=(1, None),
          height=64,
          multiline=False
        )
    self.btnConfirm = MDButton(
      MDButtonText(text="Create Budget"),
      size_hint=(1, 1),
      disabled=True
    )
    self.lblSupport.size_hint = (None, None)
    self.lblSupport.height = 0
    self.add_content_item(self.txtName)
    self.set_buttons([self.btnConfirm])

  #Binds the passed function to self.txtName's text change event
  #Used for a text validation check whenever the user types something
  def set_text_validation(self, func):
    self.txtName.bind(text=func)

  #Binds the passed function to self.btnConfirm's on release event
  def set_confirm(self, func):
    self.btnConfirm.bind(on_release=func)

  def clear_text(self):
    self.txtName.text = ""

  def get_text(self):
    return self.txtName.text

  def disable_confirm(self):
    self.btnConfirm.disabled = True

  def enable_confirm(self):
    self.btnConfirm.disabled = False

#Popup class used for creating a new Transaction/Income/Budget for the active Account/Budget - (Daunte' 10/24)
class TransactionPopup(TextDialog):
  categoryName = StringProperty("")
  def __init__(self, title, size_hint = (None, None), supportText="", icon="pencil-outline", _catList=None):
      self.txtAmount = None
      self.btnDate = None
      self.pkrDate = None
      self.lstCategory = None
      self.lblAmount = None
      self.txtDate = None
      self.lblDate = None
      self.lblCategory = None
      self.btnConfirm = None
      self.dateText = ""
      self.categoryName = "" #Used to store the selected category name
      self.catList = None
      super().__init__()
      self.set_cat_list(_catList)
      self.set_headline_text(title)
      self.set_support_text(supportText)
      self.set_icon(icon)
      self.create_content()

  def set_cat_list(self, _catList):
    self.catList = _catList

  def set_date_text(self, _text):
    self.dateText = _text
    self.lblDate.text = self.dateText

  #Create the ui elements displayed inside the popup
  def create_content(self):
    self.txtAmount = AmountInput(
      MDTextFieldLeadingIcon(icon="cash"),
      MDTextFieldHintText(text="Enter amount"),
      size_hint_x=1,
      pos_hint={'center_x': 0.5, 'center_y': 0.5},
      halign='center',
      mode="filled",
      multiline=False
    )
    self.lblDate = MDButtonText(text=self.dateText)
    self.set_date_text(datetime.today().date().strftime("%m-%d-%Y"))
    self.btnDate = MDButton(
      self.lblDate,
      MDIconButton(icon="calendar"),
      pos_hint={'center_x': 0.5, 'center_y': 0.5},
    )
    self.btnDate.bind(on_release=self.show_date_picker)
    self.create_date_picker()
    self.create_category_list()
    self.create_confirm_button()

    self.lblCategory = MDLabel(
      text="Choose Category",
      halign='left',
      adaptive_size = True
    )
    self.lblSupport.size_hint = (None, None)
    self.lblSupport.height = 0

    boxHorz = MDBoxLayout(
      self.txtAmount,
      self.btnDate,
      orientation = "horizontal",
      adaptive_height = True
    )
    boxVert = MDBoxLayout(
      orientation = "vertical",
      pos_hint={'center_x': 0.5, 'center_y': 0.5},
      size_hint_x = 1,
      adaptive_height=True
    )
    boxVert.add_widget(self.lblCategory)
    boxVert.add_widget(Spacing(0, 12))
    boxVert.add_widget(self.lstCategory)

    self.add_content_item(boxHorz)
    self.add_content_item(Spacing(0, 12))
    self.add_content_item(boxVert)
    self.set_buttons([self.btnConfirm])

  def create_confirm_button(self):
    self.btnConfirm = MDButton(
      MDButtonText(text="Create Budget"),
      size_hint=(1, None),
      disabled=True
    )

  def create_date_picker(self):
    self.pkrDate = MDModalInputDatePicker()
    self.pkrDate.bind(on_ok=self.save_selected_day)

  def show_date_picker(self, field):
    self.pkrDate.open()

  def save_selected_day(self, instance):
    self.set_date_text(self.pkrDate.get_date()[0].strftime("%m-%d-%Y"))
    self.pkrDate.dismiss()

  #ScrollingList for selecting a category
  def create_category_list(self):
    global defaultCategories
    defCats = defaultCategories
    if (self.catList):
      defCats = defCats + self.catList

    self.categoryName = defaultCategories[0].name
    self.lstCategory = MDStackLayout(
      spacing=dp(2),
      adaptive_height = True
    )
    for cat in defCats:
      chip = MDChip(
        MDChipText(text=cat.name),
        type="filter",
        selected_color="green",
        id=cat.name
      )
      chip.bind(on_release=self.uncheck_categories)
      self.lstCategory.add_widget(chip)


  def uncheck_categories(self, current):
    if not current.active:
      print(current.id)
      current.active = True
      self.set_category(current.id)
      for chip in self.lstCategory.children:
        if current is not chip:
          if chip.active:
            chip.active = False

  #When a button inside the dropdown list is pressed, store the category name and
  #change the focused button to the pressed one.
  def set_category(self, category):
    self.categoryName = category
    #self.lstCategory.select(category)

  def clear_text(self):
    self.txtAmount.text = ""
    #self.txtDate.text = datetime.today().date().strftime("%m-%d-%Y")

  #Returns the text the user typed in txtAmount as a float value
  def get_amount(self):
    return float(self.txtAmount.text)

  def get_date(self):
    return str(self.pkrDate.get_date()[0])

  def get_category(self):
    return self.categoryName

  #Binds the passed function to self.txtAmount's text change event
  #Used for a text validation check whenever the user types something
  def set_amount_validation(self, func):
    self.txtAmount.bind(text=func)

  def set_category_validation(self, func):
    self.bind(categoryName=func)

  #Binds the passed function to self.txtDate's text change event
  #Used for a text validation check whenever the user types something
  def set_date_validation(self, func):
    #self.txtDate.bind(text=func)
    pass

  #Binds the passed function to self.btnConfirm's on release event
  def set_confirm(self, func):
    self.btnConfirm.bind(on_release=func)

  def disable_confirm(self):
    self.btnConfirm.disabled = True

  def enable_confirm(self):
    self.btnConfirm.disabled = False

class EditTransactionPopup(TransactionPopup):
  def __init__(self, title, _dm, size_hint = (None, None)):
    self.dm = _dm
    super().__init__(title)


  def create_confirm_button(self):
    self.btnConfirm = MDButton(
      MDButtonText(text="Save Changes"),
      size_hint=(1, None),
      disabled=False
    )

  def set_content(self):
    self.set_date_text(self.dm._focusedTransaction["info"].get_date())
    self.txtAmount.text = str(self.dm._focusedTransaction["info"].get_amount())
  
    for chip in self.lstCategory.children:
      if chip.id == self.dm._focusedTransaction["info"].get_category().name:
        chip.active = True
      else:
        chip.active = False

class GoalPopup(TextDialog):
  def __init__(self, title, size_hint = (None, None), supportText="", icon="pencil-outline"):
    self.txtAmount = None
    self.btnConfirm = None
    super().__init__()
    self.set_headline_text(title)
    self.set_support_text(supportText)
    self.set_icon(icon)
    self.create_content()

  def create_content(self):
    self.txtAmount = AmountInput(
      MDTextFieldLeadingIcon(icon="cash"),
      MDTextFieldHintText(text="Enter amount"),
      size_hint_x=1,
      pos_hint={'center_x': 0.5, 'center_y': 0.5},
      halign='center',
      mode="filled",
      multiline=False
    )
    self.btnConfirm = MDButton(
      MDButtonText(text="Save Changes"),
      size_hint=(1, None),
      disabled=False
    )
    self.add_content_item(self.txtAmount)
    self.set_buttons([self.btnConfirm])

  def get_text(self):
    return self.txtAmount.text

  def set_confirm(self, func):
    self.btnConfirm.bind(on_release=func)

  def disable_confirm(self):
    self.btnConfirm.disabled = True

  def enable_confirm(self):
    self.btnConfirm.disabled = False

  def set_amount_validation(self, func):
    self.txtAmount.bind(text=func)