from Xemonity import *

if __name__ == "__main__":
    ls = XmntUIList(title="Setup")
    ls.connect_element(Counter("iq","IQ",50,0,sys.maxsize))
    ls.connect_element(Counter("chromos","Chromosome",46,0,100))
    print(ls.show_sync())