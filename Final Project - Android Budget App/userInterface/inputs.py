import re
from kivymd.uix.textfield import MDTextField

#Subclass of 'TextInput' that only accepts floating point values as text entry
class AmountInput(MDTextField):
  pattern=re.compile('[^0-9]')

  def insert_text(self, substring, from_undo=False):
    pat = self.pattern

    if '.' in self.text:
      s = re.sub(pat, '', substring)
    else:
      s = '.'.join(
        re.sub(pat, '', s)
        for s in substring.split('.', 1)
      )
    return super().insert_text(s, from_undo)
