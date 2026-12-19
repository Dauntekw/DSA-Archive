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
  def __init__(self, _amount):
    super().__init__()
    self.params["amount"] = _amount