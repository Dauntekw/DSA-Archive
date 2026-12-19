import os

from userInterface.utilities import dm, mainScreen
from userInterface.menuScreen import MenuScreen
from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import SlideTransition
from kivymd.uix.screenmanager import MDScreenManager
from kivy.logger import Logger


class BudgetApp(MDApp):

  def build(self):
    Logger.info("BudgetApp: Loading account data")
    dm.read_account_JSON()

    Logger.info("BudgetApp: Loading KV file")
    Builder.load_file(
      os.path.join(os.path.dirname(__file__), "main.kv")
    )

    Logger.info("BudgetApp: Creating screen manager")
    self.sm = MDScreenManager(
      transition=SlideTransition()
    )

    Logger.info("BudgetApp: Creating menu screen")
    mainScreen.append(
      MenuScreen(self, dm, name="screen_Menu")
    )

    self.sm.add_widget(mainScreen[0])
    self.sm.current = "screen_Menu"

    Logger.info("BudgetApp: Populating account data")
    mainScreen[0].populate_account_data()

    Logger.info("BudgetApp: Build completed successfully")

    return self.sm


if __name__ == "__main__":
  app = BudgetApp()
  app.run()