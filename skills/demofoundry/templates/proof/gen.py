"""Proof markup for __LIB__, from the same ui.py functions episodes use.

  demofoundry kit proof __LIB__
"""
import os

from demofoundry import kit, studio

S = studio.Studio(os.path.dirname(os.path.abspath(__file__)))
ui = S.ui()

kit.write_proof(__file__, markup={
    # 'card': ui.card('c'),
}, anchors={
    # 'button': ui.BUTTON,
})
