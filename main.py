import os
import sys
import csv
import pandas as pd
from art import *


#  ########################################################################
#  ART
#  ########################################################################
tprint('DOUGH TRACKER')

#  ########################################################################
#  READ IN DATA AND PULL OUT NEEDED INFORNATION
#  ########################################################################

try:
    cwd_list = os.listdir()

    file_names = []
    for x in cwd_list:
        if '.csv' in x:
            file_names.append(x)
    
    if len(file_names) == 0: 
        raise Exception("No .csv files in directory")

    if len(file_names) > 1:
        raise Exception("Too many .csv files in directory")
        
    file = file_names[0]
        
    data = pd.read_csv(file, skip_blank_lines=True, dtype=str, keep_default_na=False)

except UnicodeDecodeError:
    # Find Problem Line
    with open(file, 'r') as f:
        reader = csv.reader(f)

        for row in reader:
            name = row[1]
            if name.strip() == 'DAIRYMAID NESTLÉ ROLO 90ML':
                line_number = reader.line_num
                line_data = row
                line_data[1] = 'DAIRYMAID NESTLE ROLO 90ML'
                new_line_data = ', '.join(line_data) + '\n'

    # Change Problem Line
    with open(file, 'r') as f:
        content = f.readlines()
    
    content[line_number - 1] = new_line_data

    # Write New Line To CSV File 
    with open(file, 'w') as f:
        f.writelines(content)

    print('UnicodeDecodeError, Re-encoding...')

    # Get Data Into Dataframe
    data = pd.read_csv(file, skip_blank_lines=True, dtype=str, keep_default_na=False)
     
except Exception as error:
    print(f'Somthing went wrong: {error}')
    os.system('pause')
    sys.exit(1)

# Extract columns and strip white space
data_extract = data.iloc[:, [1, 6]].values.tolist()

data_extracted_list = []
data_extracted_list_names = []

for x in data_extract:
    name = x[0].strip()
    quantity = x[1].strip()
    if name != 'Stock Description':
        if name != '':
            data_extracted_list.append([name, quantity])
            data_extracted_list_names.append(name)

# Remove duplicate
data_names_filtered = list(set(data_extracted_list_names))

# Create dic and add totals 
dough_items = {}

for x in data_names_filtered:
    if x !='':
        dough_items[x] = 0
    
for x in data_extracted_list:
        dough_items[x[0]] += float(x[1])

#  ########################################################################
#  FUNCTIONS
#  ########################################################################

def dough():
    dough_products = {'PIZZA SLICE (FPG)' : 0.0,
                    'PIZZA SLICE (CHICKEN MAYO)' : 0.0,
                    'PIZZA SLICE MINI (CHICKEN MA' : 0.0,                    
                    'VETKOEK PLAIN (FPG)' : 0.0,
                    'VETKOEK CHICKEN MAYO (FPG)' : 0.0,
                    'VETKOEK MINCE (FPG)' : 0.0                        
                    }
     
    for name, quantity in dough_items.items():
          if name in dough_products:
              dough_products[name] += quantity

    for x, y in dough_products.items():
        print(f'{x} = {y}')
        input()
    
    
#  ########################################################################
#  RUN PROGRAM
#  ########################################################################

dough()