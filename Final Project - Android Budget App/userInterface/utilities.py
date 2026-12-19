from enum import Enum
from data.dataManager import DataManager
from kivymd.uix.widget import MDWidget

# Declare globals here
dm = DataManager()
mainScreen = []
accountScreens = []
app = None

#Enum for common UI element sizes
class UI_SIZES(Enum):
  BUTTON_HEIGHT = 64
  BUTTON_WIDTH_MIN = 120
  LABEL_HEIGHT_MIN = 64
  PADDING = 4
  BUTTON_SPACING = 32

#Blank widget purely for spacing between other widgets inside BoxLayouts
class Spacing(MDWidget):
  def __init__(self, width = 0, height = 0, **kwargs):
    super().__init__(size_hint=(None, None), width=width, height=height, **kwargs)

def list_swap(_list, _a, _b):
  temp = _list[_a]
  _list[_a] = _list[_b]
  _list[_b] = temp

def quick_sort_partition(_list, _low, _high, _comp):
  end = _high - 1
  pivot = _list[end]
  i = _low

  for j in range(_low, end):
    if (_comp(_list[j], pivot)):
      list_swap(_list, i, j)
      i += 1

  list_swap(_list, i, end)
  return i
  

def quick_sort(_list, _low, _high, _comp):
  if (_low >= _high):
    return
  pivot = quick_sort_partition(_list, _low, _high, _comp)
  quick_sort(_list, _low, pivot, _comp)
  quick_sort(_list, pivot + 1, _high, _comp)