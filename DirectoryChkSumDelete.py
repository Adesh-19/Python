

import sys
import os
import hashlib

def CalculateChkSum(FileName):
    
    fobj = open(FileName,"rb")

    hobj = hashlib.md5()

    Buffer = fobj.read(1024)

    while(len(Buffer) > 0):
        hobj.update(Buffer)
        Buffer = fobj.read(1024)

    fobj.close()

    return hobj.hexdigest()


def FindDuplicate(DirectoryName):

    Ret = False

    Ret = os.path.exists(DirectoryName)

    if Ret == False:
        print("Path Is Invalid")
        return

    Ret = os.path.isdir(DirectoryName)

    if Ret == False:
        print("It is not a Directory")
        return


    Duplicate = {}

   

    for FolderName,SubFolder,FileName in os.walk(DirectoryName):

        for fname in FileName:

            fname = os.path.join(FolderName,fname)

            ChkSum = CalculateChkSum(fname)

            print(f"{fname}:{ChkSum}")

            if ChkSum in Duplicate:
                
                Duplicate[ChkSum].append(fname)
            else:
               
                Duplicate[ChkSum] = [fname]

    return Duplicate

def DeleteDuplicate(DirectoryName):

    MyDict = FindDuplicate(DirectoryName)

    Result = list(filter(lambda X : len(X) > 1,MyDict.values()))

    return Result

def main():
    
    Data = DeleteDuplicate("Test")

    print(Data)


if __name__ == "__main__":
    main()
