# Lab 5 - Static Code Analysis
# ARVIND SRINATH K T PESU RR CSE STAFF
# •
# 11:32 AM
# 100 points
# Due Today
# Refer attached Static Code Analysis handout

# Deliverables:
# A cleaned and updated version of inventory_system.py with at least four issues fixed
# A filled-out table documenting the identified issues and how they were addressed
# Answers to reflection questions provided in the lab.

# Google Form Link - https://forms.gle/Y8PHueemHQngdsow8
# inventory_system.py
# Text
# Lab_5_Static_code_analysis_Student_handout.docx
# Microsoft Word
# Lab 5 - Static Code Analysis
# Google Forms
# Class comments
# Your work
# Assigned
# Work cannot be turned in after the due date
# Private comments

import json
import logging
from datetime import datetime

# Global variable
stock_data = {}

def addItem(item="default", qty=0, logs=[]):
    if not item:
        return
    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append("%s: Added %d of %s" % (str(datetime.now()), qty, item))

def removeItem(item, qty):
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except:
        pass

def getQty(item):
    return stock_data[item]

def loadData(file="inventory.json"):
    f = open(file, "r")
    global stock_data
    stock_data = json.loads(f.read())
    f.close()

def saveData(file="inventory.json"):
    f = open(file, "w")
    f.write(json.dumps(stock_data))
    f.close()

def printData():
    print("Items Report")
    for i in stock_data:
        print(i, "->", stock_data[i])

def checkLowItems(threshold=5):
    result = []
    for i in stock_data:
        if stock_data[i] < threshold:
            result.append(i)
    return result

def main():
    addItem("apple", 10)
    addItem("banana", -2)
    addItem(123, "ten")  # invalid types, no check
    removeItem("apple", 3)
    removeItem("orange", 1)
    print("Apple stock:", getQty("apple"))
    print("Low items:", checkLowItems())
    saveData()
    loadData()
    printData()
    eval("print('eval used')")  # dangerous

main()
