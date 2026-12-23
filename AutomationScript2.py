
import sys

def main():

    if(len(sys.argv) == 2):
        DirectoryName = sys.argv[1]
        print("Dirctory Name:",DirectoryName)

    else:
        print("Invalid number of parameter.")

if __name__ == "__main__":
    main()
