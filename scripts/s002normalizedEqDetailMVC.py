#s002normalizedEqDetailMVC.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason009")
lse.errToFile()
###
import os
lse.print("PYTHONHOME:"+os.environ.get("PYTHONHOME"))
lse.print("PYTHONPATH:"+os.environ.get("PYTHONPATH"))
lse.print("PATH:"+os.environ.get("PATH"))
###
import sys
tk.updateMainLabel(\
"'s002normalizedEqDetailMVC.py' \n" +
"'Normalized Tables' are Superior in the ExtenSibiLity. " + \
"'Cause it Has Only to 'Insert Rows' When it Needs to Add Some of Detail Informations." )
###
try :
  noop=0 # replace with your Code.
  import sqlite3
  ###import numpy as np
except Exception as e :
  lse.printExc(e)

#### Main Thread;;
dbname = lse.sandBoxProjDirPath + '/scripts/pjDataModel.db'
# 1.Connect DataBase;;
conn = sqlite3.connect(dbname)

# 2. Create Cursor;;
cur = conn.cursor()

# 3. Create Table equipment;
cur.execute("SELECT count(*) FROM sqlite_master WHERE type='table' and name='equipment'")
rowCount = cur.fetchone()[0]
if rowCount == 1 :
  cur.execute("drop table equipment")
  conn.commit()
##
cur.execute(
"""
CREATE TABLE equipment (
locCode integer,
eqGroupCode integer,
eqCode integer,
eqNumber integer,
eqName text,
primary key (locCode, eqGroupCode, eqCode, eqNumber)
)
"""
)
cur.execute(
"""
INSERT INTO equipment values
( 1,2,1,1,"tv" ),
( 2,2,1,1,"tv" ),
( 1,2,2,1,"radio" ),
( 1,2,3,1,"video" )
"""
)
## Line67;;
## 4. Create Table normalizedEqDetail;;
cur.execute("SELECT count(*) FROM sqlite_master WHERE type='table' and name='normalizedEqDetail'")
rowCount = cur.fetchone()[0]
if  rowCount == 1 :
  cur.execute("drop table normalizedEqDetail")
  conn.commit()
cur.execute(
"""
CREATE TABLE normalizedEqDetail(
locCode integer,
eqGroupCode integer,
eqCode integer,
eqNumber integer,
key text,
value text,
primary key (locCode, eqGroupCode, eqCode, eqNumber, key)
)
"""
)
cur.execute(
"""
INSERT INTO normalizedEqDetail values
( 1,2,1,1, "beginUsingDateTime", "2022/11/16 06:35:12"),
( 1,2,1,1, "manufacturer", "PineApple"),
( 1,2,1,1, "manufacProductName","PineAppleTV14"),
( 1,2,1,1, "manufacProductCode", "12345"),
( 1,2,1,1, "manufacDateTime", "2012/11/16 06:35:12"),
( 1,2,1,1, "usingCondition", "Don't Use Inside Water")
"""
)
cur.execute(
"""
INSERT INTO normalizedEqDetail values
( 1,2,2,1, "beginUsingDateTime", "2022/11/16 06:35:12"),
( 1,2,2,1, "manufacturer", "PineApple"),
( 1,2,2,1, "manufacProductName","PineAppleRadio14"),
( 1,2,2,1, "manufacProductCode", "12345"),
( 1,2,2,1, "manufacDateTime", "2012/11/16 06:35:12"),
( 1,2,2,1, "usingCondition", "Don't Use Inside Water")
"""
)
cur.execute(
"""
INSERT INTO normalizedEqDetail values
( 2,2,1,1, "beginUsingDateTime", "2022/11/20 06:35:12"),
( 2,2,1,1, "manufacturer", "PineApple"),
( 2,2,1,1, "manufacProductName","PineAppleTV14"),
( 2,2,1,1, "manufacProductCode", "12345"),
( 2,2,1,1, "manufacDateTime", "2012/11/16 06:35:12"),
( 2,2,1,1, "usingCondition", "Don't Use Inside Water")
"""
)

### 5. Create Table dispOrder;;
cur.execute("SELECT count(*) FROM sqlite_master WHERE type='table' and name='dispOrder'")
rowCount = cur.fetchone()[0]
if  rowCount == 1 :
  cur.execute("drop table dispOrder")
  conn.commit()
cur.execute(
"""
CREATE TABLE dispOrder (
dispOrder integer,
key text,
primary key (dispOrder)
)
"""
)
cur.execute(
"""
INSERT INTO dispOrder values
( 1, "beginUsingDateTime" ),
( 2, "manufacturer" ),
( 3, "manufacProductName" ),
( 4, "manufacProductCode" ),
( 5, "manufacDateTime" ),
( 6, "usingCondition" )
"""
)

# 6. Commit Database;;
conn.commit()

#### Line 177;;
# 7. Get Data from DataModel.
selectPart=\
"""
SELECT count(*)
"""
fromPart=\
"""
FROM
equipment e,
normalizedEqDetail d,
dispOrder o
WHERE
e.locCode = d.locCode and
e.eqGroupCode = d.eqGroupCode and
e.eqCode = d.eqCode and
e.eqNumber = d.eqNumber and
d.key = "manufacProductName" and
d.value = "PineAppleTV14" and
d.key = o.key
ORDER BY o.dispOrder
"""
cur.execute( selectPart + fromPart )
eqRowCount = cur.fetchone()[0]
####
selectPart=\
"""
SELECT
e.locCode, e.eqGroupCode, e.eqCode, e.eqNumber, eqName,
value
"""
cur.execute( selectPart + fromPart )

# 8. Show View Horizontally;;
foundEqList=[]
##rowCount = len( cur ) ## Cursor doesNot have len();;
for row in cur :
  columnCount=len(row)
  foundEqList.append( row )
eqColumnCount = columnCount - 1
####
tempStr = ""
for row in foundEqList :
  locCode = str( row[ 0 ] )
  eqGroupCode = str( row[ 1 ] )
  eqCode = str( row[ 2 ] )
  eqNumber = str( row[ 3 ] )
  eqName = row[ 4 ]
  tempStr += \
    locCode + "," + \
    eqGroupCode + "," + \
    eqCode + "," + \
    eqNumber + "," + \
    eqName + ","
  ####
  selectPart=\
"""
SELECT count(*)
"""
  fromPart=\
"""
FROM
normalizedEqDetail d,
dispOrder o
WHERE
""" + \
"locCode = '" + str(locCode) + "' and "  + \
"eqGroupCode = '" + str(eqGroupCode) + "' and "  + \
"eqCode = '" + str(eqCode) + "' and "  + \
"eqNumber = '" + str(eqNumber) + "' and " + \
"""
d.key = o.key
ORDER BY o.dispOrder
"""

  cur.execute( selectPart + fromPart )
  eqDetailRowCount = cur.fetchone()[0]
  selectPart=\
"""
SELECT value
"""
  cur.execute( selectPart + fromPart )
  ###eqDetailRowCount = len( cur ) ## Cursor doesNot have len();;
  for eqDetailRow in cur :
    tempStr += eqDetailRow[ 0 ] + ","
  tempStr = tempStr[:-1] + "\n"
tk.title("")
lse.print( "** Show View Horizontal (" + \
str( eqColumnCount + eqDetailRowCount ) + "," + \
str(eqRowCount) + ") **" )
lse.print(tempStr)

### 9. Close Cursor and DataBase;;
cur.close()
conn.close()

###
def gameLoop():
    noope=0 # Replace with your Code.
###
def keyPress(eventKeySym) :
  if eventKeySym == "ControlC" :
    tk.updateMainLabel("eventKeySym:" + eventKeySym)
###
tk.startTimerFunctionAfter("TutorialSeason009:s002normalizedEqDetailMVC.gameLoop", 0.1)

tk.bindKeyPressFunction("TutorialSeason009:s002normalizedEqDetailMVC.keyPress")
