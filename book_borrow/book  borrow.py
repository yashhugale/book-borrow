
lstBorrow = [3, 5, 0, 2, 5, 1, 0, 4]

iTotal = 0
for iValue in lstBorrow:
    iTotal = iTotal + iValue

fAverage = iTotal / len(lstBorrow)


iMinimum = lstBorrow[0]

for iValue in lstBorrow:
    if iValue < iMinimum:
        iMinimum = iValue


iZeroCount = 0

for iValue in lstBorrow:
    if iValue == 0:
        iZeroCount = iZeroCount + 1


iMode = lstBorrow[0]
iMaxCount = 0

for iValue in lstBorrow:
    iCount = 0

    for iTemp in lstBorrow:
        if iValue == iTemp:
            iCount = iCount + 1

    if iCount > iMaxCount:
        iMaxCount = iCount
        iMode = iValue

print("Borrowing Records:", lstBorrow)
print("Average:", fAverage)
print("Minimum:", iMinimum)
print("Zero Borrow Count:", iZeroCount)
print("Mode:", iMode)