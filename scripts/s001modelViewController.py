#s001modelViewController.py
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
"'s001modelViewController.py' \n" + \
"'UnNormalized Tables' are Inferior in the ExtenSibiLity. " + \
"'Cause it Needs to 'Add Columns' When it Needs to Add Some of Detail Informations." )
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
### Line67;;
### 4. Create Table eqDetail;;
cur.execute("SELECT count(*) FROM sqlite_master WHERE type='table' and name='eqDetail'")
rowCount = cur.fetchone()[0]
if rowCount == 1 :
  cur.execute("drop table eqDetail")
  conn.commit()
cur.execute(
"""
CREATE TABLE eqDetail(
locCode integer,
eqGroupCode integer,
eqCode integer,
eqNumber integer,
beginUsingDateTime text,
manufacturer text,
manufacProductName text,
manufacProductCode integer,
manufacDateTime text,
UsingCondition text,
primary key (locCode, eqGroupCode, eqCode, eqNumber)
)
"""
)
cur.execute(
"""
INSERT INTO eqDetail values(
1,2,1,1,
"2022/11/16 06:35:12",
"PineApple","PineAppleTV14",12345,
"2012/11/16 06:35:12",
"Don't Use Inside Water"
)
"""
)
cur.execute(
"""
INSERT INTO eqDetail values(
1,2,2,1,
"2022/11/16 06:35:12",
"PineApple","PineAppleRadio14",12345,
"2012/11/16 06:35:12",
"Don't Use Inside Water"
)
"""
)
cur.execute(
"""
INSERT INTO eqDetail values(
2,2,1,1,
"2022/11/20 06:35:12",
"PineApple","PineAppleTV14",12345,
"2012/11/16 06:35:12",
"Don't Use Inside Water"
)
"""
)


# 5. Commit Database;;
conn.commit()

# 6. Get Data from Model.
cur.execute(
"""
SELECT count(*)
FROM equipment e, eqDetail d
where
e.locCode = d.locCode and
e.eqGroupCode = d.eqGroupCode and
e.eqCode = d.eqCode and
e.eqNumber = d.eqNumber and
d.manufacProductName = "PineAppleTV14"
"""
)
rowCount = cur.fetchone()[0]
####
cur.execute(
"""
SELECT
e.locCode, e.eqGroupCode, e.eqCode, e.eqNumber, eqName,
beginUsingDateTime,
manufacturer,
manufacProductName,
manufacProductCode,
manufacDateTime,
UsingCondition
FROM equipment e, eqDetail d
where
e.locCode = d.locCode and
e.eqGroupCode = d.eqGroupCode and
e.eqCode = d.eqCode and
e.eqNumber = d.eqNumber and
d.manufacProductName = "PineAppleTV14"
"""
)

# 7. Show View Horizontally;;
tempStr=""
for row in cur :
  columnCount = len(row)
  for i in range(0,columnCount) :
    tempStr+=str(row[i])+','
  tempStr = tempStr[:-1] +'\n'
tk.title("")
lse.print( "** Show View Horizontal (" + \
str(columnCount) + "," + str(rowCount) + ") **" )
lse.print(tempStr)

### 8. Close Cursor and DataBase;;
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
tk.startTimerFunctionAfter("TutorialSeason009:s001modelViewController.gameLoop", 0.1)

tk.bindKeyPressFunction("TutorialSeason009:s001modelViewController.keyPress")
