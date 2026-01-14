# ============================================
# PART 1: Import the sys module
# ============================================

import sys
# sys = "system module" in Python
# It gives access to system-level info like:
#   - sys.argv  = command line arguments
#   - sys.version = Python version
#   - sys.exit() = exit program
# Think: "system control panel" for your script
import pandas as pd

# ============================================
# PART 2: Print all arguments received
# ============================================

print("arguments", sys.argv)
# sys.argv = list of ALL arguments passed to script
# sys.argv ALWAYS includes script name at index 0
# Example output:
#   python script.py 1 2 3
#   sys.argv = ['script.py', '1', '2', '3']


# ============================================
# PART 3: Extract day from arguments
# ============================================

month = int(sys.argv[1])
# sys.argv[1] = FIRST argument (after script name)
# int() = convert string to integer
# Example:
#   python script.py 15
#   sys.argv[1] = '15' (string)
#   int('15') = 15 (number)
#   day = 15

df = pd.DataFrame({"day": [1, 2], "num_passengers": [3, 4]})
df['month'] = month
print(df.head())
# ============================================
# PART 4: Use the day parameter
# ============================================

df.to_parquet(f"output_day_{sys.argv[1]}.parquet")

print(f"Running pipeline for month = {month}")
# f-string = formatted string
# {day} = insert day value into text
# Example output:
#   Running pipeline for day 15
