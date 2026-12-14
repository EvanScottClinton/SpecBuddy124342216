import os

# Tests always use the mock AI, so they are fast, free and give the same result every time
os.environ["SPECBUDDY_USE_MOCK"] = "1"