import tkinter , os
from tkinter.scrolledtext import ScrolledText

BASE_DIR=os.path.dirname(os.path.abspath(__file__))

INST = {"NOP"  : "0000" , "ADD"  : "0001" , "SUB"  : "0010" , "AND " : "0011" , "OR"   : "0100" ,
        "ADDI" : "0101" , "SUBI" : "0110" , "ANDI" : "0111" , "ORI"  : "1000" , "LDUR" : "1001" , 
        "STUR" :"1010"  , "B"    : "1011" , "CBZ"  : "1100" , "CBNZ" : "1101"}

REG = {"X0"  : "00000" , "X1"  : "00001" , "X2"  : "00010" , "X3"  : "00011" , "X4"  : "00100" , 
       "X5"  : "00101" , "X6"  : "00110" , "X7"  : "00111" , "X8"  : "01000" , "X9"  : "01001" , 
       "X10" : "01010" , "X11" : "01011" , "X12" : "01100" , "X13" : "01101" , "X14" : "01110" , 
       "X15" : "01111" , "X16" : "10000" , "X17" : "10001" , "X18" : "10010" , "X19" : "10011" , 
       "X20" : "10100" , "X21" : "10101" , "X22" : "10110" , "X23" : "10111" , "X24" : "11000" , 
       "X25" : "11001" , "X26" : "11010" , "X27" : "11011" , "X28" : "11100" , "X29" : "11101" ,
       "X30" : "11110" , "X31" : "11111" , "XZR" : "11111"}

def int_to_twocomp(num : int , minlen =None)->str:
    '''
    returns num->two's complement.
    if minlen is int : returning number will be extended to match.
    minlen cannot be smaller than actual num len, or it will raise Exception
    '''
    num=int(num)
    if(minlen==None):
        if(num>=0):
            bin="{0:b}".format(num)
            return "0"+str(bin)
        else:
            posbin="0"+"{0:b}".format(abs(num))
            one_comp=""
            for d in posbin:
                if(d=="0"):
                    one_comp+="1"
                else:
                    one_comp+="0"
            two_comp="{0:b}".format(int(one_comp,2)+int("1",2))
            return two_comp
    else:
        if(type(minlen)!= int):
            raise Exception("Invalid minlen type")
        else:
            if(minlen<1):
                raise Exception("minlen cannot be smaller than 1")
    if(num>=0):
        bin="{0:b}".format(num)
        ret = "0"+str(bin)
        if(len(ret)>minlen):
            raise Exception("minlen too small")
        for i in range(0, minlen-len(ret)):
            ret = "0"+ret
        return ret
    else:
        posbin="0"+"{0:b}".format(abs(num))
        one_comp=""
        for d in posbin:
            if(d=="0"):
                one_comp+="1"
            else:
                one_comp+="0"
        two_comp="{0:b}".format(int(one_comp,2)+int("1",2))
        if(len(two_comp)>minlen):
            raise Exception("minlen too small")
        for i in range(0, minlen-len(two_comp)):
            two_comp = "1"+two_comp
        return two_comp

def exact_find(origin : str , findstr : str)->int:
    '''
    for op only!!
    '''
    loc =-1
    loc = origin.find(findstr)
    if(loc!=0):
        return -1
    else:
        modstr = origin[loc+len(findstr):]
        if(len(modstr)==0):
            return loc
        if(modstr[0]!=" "):
            return -1
        else:
            return loc

def op_to_list(op : str , instdict :dict,regdict:dict)->list:
    '''
    R       opcode Rd, Rn, Rm   ->   [opcode , Rm, Rn, Rd]    ADD,SUB,AND,OR
    I       opcode Rd, Rn, Imm  ->   [opcode , Imm,Rn, Rd]    ADDI,SUBI,ANDI,ORI
    D       opcode Rt, [Rn,Imm] ->   [opcode , Imm,Rb, Rt]    LDUR,STUR
    B    lb:opcode Imm, 0, 0    ->   [opcode , Imm,0,  0 ]    B
    CB   lb:opcode Imm, 0, Rt   ->   [opcode , Imm,0,  Rt]    CBZ,CBNZ
    '''
    retlist=[]
    reglist=[]
    op=op.strip()
    if(op.find(":")!=-1):
        label = op[:op.find(":")].strip()
        op=op[op.find(":")+1:].strip()
        if len(label)<=0:
            raise Exception("incorrect label")
        for ch in label:
            if ch.isdecimal() or ch==" ":
                raise Exception("label cannot contain number or space")
        retlist.append(label)
        if (label in instdict) or (label in regdict):
            raise Exception("Label name cannot be inst or reg! error label : "+label)
        #print(f"found label : {label} , op is {op}")
    for key,value in instdict.items():
        loc=  exact_find(op , key)
        if(loc==0):
            retlist.append(key)
            break
    if(loc==-1):
        raise Exception("Incorrect operaton : "+op)
    else:
        op = op[len(key):].strip()
    if(key == "ADD" or key == "SUB" or key == "AND" or key == "OR"):
        for reg in op.split(","):
            reglist.append(reg.strip())
            if len(reglist)>3:
                raise "incorrect reg count"
            if reg.strip() not in regdict:
                str = f"incorrect reg : {reg}"
                raise Exception(str)
        retlist.append(reglist[2])
        retlist.append(reglist[1])
        retlist.append(reglist[0])
        return retlist
    elif(key=="NOP"):
        retlist.append(["NOP" , "X0" , "X0" , "X0"])
        return retlist
    elif(key=="ADDI"or key=="SUBI" or key=="ANDI" or key=="ORI"):
        for reg in op.split(","):
            reglist.append(reg.strip())
        retlist.append(int_to_twocomp(reglist[2],5))
        retlist.append(reglist[1])
        retlist.append(reglist[0])
        return retlist
    elif(key == "LDUR" or key=="STUR"):
        memaddr = op[op.find("[")+1:op.find("]")]
        memlist=[]
        for reg in memaddr.split(","):
            memlist.append(reg.strip())
        for reg in op.split(","):
            memlist.append(reg.strip())
            break
        retlist.append(int_to_twocomp(memlist[1] , 5))
        retlist.append(memlist[0])
        retlist.append(memlist[2])
        return retlist
    elif(key=="B"):
        retlist.append(op)
        return retlist
    elif(key=="CBZ" or key=="CBNZ"):
        for reg in op.split(","):
            reglist.append(reg.strip())  #first one is actually imm not reg
        retlist.append(reglist[1])
        retlist.append(reglist[0])
        
        return retlist

def oplist_to_mach(op_list_list : list , instdict : dict , regdict : dict)->list:
    label_list=[]
    retlist=[]
    reserve_list = []
    retstr = ""
    mach_ret_list=[]
    oplen = len(op_list_list)
    print("oplen : ",oplen)
    for i,op_list in enumerate(op_list_list):
        retstr=""
        if(op_list[0] in instdict):
            print(f"is not label  {op_list[0]}")
            if(op_list[0] == "NOP"):
                retstr += "0000000000000000000"
                retlist.append({"mach" : retstr , "line" : i})
            elif(op_list[0] == "ADD" or op_list[0] == "SUB" or op_list[0] == "AND" or op_list[0] == "OR"):
                retstr+=instdict[op_list[0]]
                retstr+=regdict[op_list[1]]
                retstr+=regdict[op_list[2]]
                retstr = retstr + regdict[op_list[3]]
                retlist.append({"mach":retstr , "line" : i})
            elif(op_list[0] == "ADDI" or op_list[0] == "SUBI" or op_list[0] == "ANDI" or op_list[0] == "ORI"):
                retstr+=instdict[op_list[0]]
                retstr+=op_list[1]
                retstr+=regdict[op_list[2]]
                retstr=retstr+regdict[op_list[3]]
                retlist.append({"mach":retstr , "line" : i})
            elif(op_list[0] == "LDUR" or op_list[0] == "STUR"):
                retstr+=instdict[op_list[0]]
                retstr+=op_list[1]
                retstr+=regdict[op_list[2]]
                retstr=retstr+regdict[op_list[3]]
                retlist.append({"mach":retstr , "line" : i})
            elif(op_list[0] == "B"):
                retstr+=instdict[op_list[0]]
                retstr+=op_list[1]
                retstr+="0000000000"
                reserve_list.append({"op" : op_list_list[i] , "line":i , "label_name" : op_list[1]})
            elif(op_list[0] =="CBZ" or op_list[0]=="CBNZ"):
                retstr+=instdict[op_list[0]]
                retstr+=op_list[1]
                retstr+="00000"
                retstr+=regdict[op_list[2]]
                reserve_list.append({"op" : op_list_list[i] , "line":i , "label_name" : op_list[1]})
        else:
            print(f"is label  {op_list[0]}")
            label_list.append({"label_name" : op_list[0] , "line" : i})
            if(op_list[1] == "NOP"):
                retstr += "0000000000000000000"
                retlist.append({"mach" : retstr , "line" : i})
            elif(op_list[1] == "ADD" or op_list[1] == "SUB" or op_list[1] == "AND" or op_list[1] == "OR"):
                retstr+=instdict[op_list[1]]
                retstr+=regdict[op_list[2]]
                retstr+=regdict[op_list[3]]
                retstr = retstr + regdict[op_list[4]]
                retlist.append({"mach":retstr , "line" : i})
            elif(op_list[1] == "ADDI" or op_list[1] == "SUBI" or op_list[1] == "ANDI" or op_list[1] == "ORI"):
                retstr+=instdict[op_list[1]]
                retstr+=op_list[2]
                retstr+=regdict[op_list[3]]
                retstr=retstr+regdict[op_list[4]]
                retlist.append({"mach":retstr , "line" : i})
            elif(op_list[1] == "LDUR" or op_list[1] == "STUR"):
                retstr+=instdict[op_list[1]]
                retstr+=op_list[2]
                retstr+=regdict[op_list[3]]
                retstr=retstr+regdict[op_list[4]]
                retlist.append({"mach":retstr , "line" : i})
            elif(op_list[1] == "B"):
                retstr+=instdict[op_list[1]]
                retstr+=op_list[2]
                retstr+="0000000000"
                reserve_list.append({"op" : op_list_list[i] , "line":i , "label_name" : op_list[2]})
            elif(op_list[1] =="CBZ" or op_list[1]=="CBNZ"):
                retstr+=instdict[op_list[1]]
                retstr+=op_list[2]
                retstr+="00000"
                retstr+=regdict[op_list[3]]
                reserve_list.append({"op" : op_list_list[i] , "line":i , "label_name" : op_list[2]})
    retstr=""

    print("retlist : ",retlist)
    print("reserve_list : ",reserve_list)

    print("label_list : ",label_list)
    label_check = []
    for label_dict in label_list:
        if label_dict["label_name"] not in label_check:
            label_check.append(label_dict["label_name"])
        else:
            raise Exception("same label names")
    for reserve_label_dict in reserve_list:
        if reserve_label_dict["label_name"] not in label_check:
            raise Exception(f"could not find label : {reserve_label_dict['label_name']} , line : {reserve_label_dict['line']}")
    for label_dict in label_list:
        retstr=""
        findlabel = label_dict["label_name"]
        for reserve_label_dict in reserve_list:
            retstr=""
            if findlabel==reserve_label_dict["label_name"]:
                #print("found label : ",findlabel , "  dict : ",reserve_label_dict ,"  line : ",reserve_label_dict["line"])
                
                linediff = int(label_dict["line"])-int(reserve_label_dict["line"])
                reserved_op = reserve_label_dict["op"]
                if(reserved_op[0] == "CBZ" or reserved_op[0]=="CBNZ"):
                    retstr+=instdict[reserved_op[0]]
                    retstr+=int_to_twocomp(linediff,5)
                    retstr+="00000"
                    retstr+=regdict[reserved_op[2]]
                    retlist.append({"mach" : retstr , "line" : reserve_label_dict["line"]})
                elif(reserved_op[0]=="B"):
                    retstr+=instdict[reserved_op[0]]
                    retstr+=int_to_twocomp(linediff,5)
                    retstr+="0000000000"
                    retlist.append({"mach" : retstr , "line" : reserve_label_dict["line"]})
    print("retlist : ",retlist)
    for i in range(0, oplen):
        for j in range(0,len(retlist)):
            if retlist[j]["line"] == i:
                mach_ret_list.append(retlist[j]["mach"])
                break
    print("fin mach_ret_list : ",mach_ret_list)
    return mach_ret_list

class App(tkinter.Tk):
    def __init__(self):
        super().__init__()
        ws = self.winfo_screenwidth()
        hs = self.winfo_screenheight()
        self.geometry("779x600+"+str(int(ws/2 - 400)) + "+" + str(int(hs/2-250)))
        self.resizable(0,0)
        
        text_frame_height = 560
        self.frame = tkinter.Frame(width = 400, height = text_frame_height, relief="solid", borderwidth = 0)
        self.frame.grid(row=0, column=0)
        
        self.frame2 = tkinter.Frame(width = 400, height = text_frame_height, relief="solid", borderwidth = 0)
        self.frame2.grid(row=0, column=1)
        
        self.btnframe = tkinter.Frame(width = 800, height = 400-text_frame_height, relief = "solid" , borderwidth = 0)
        self.btnframe.grid(row=1, column=0)
        
        self.asm_text = ScrolledText(master=self.frame, width=52, height = 42)
        self.asm_text.pack(fill=tkinter.BOTH,expand=True,padx=1,pady=1)
        
        self.machine_text = ScrolledText(master=self.frame2, width=52, height = 42)
        self.machine_text.pack(fill=tkinter.BOTH,side=tkinter.RIGHT, expand=True,padx=1,pady=1)
        self.machine_text["background"]="gray95"
        self.machine_text["state"]="disabled"
        
        self.button = tkinter.Button(master=self.btnframe , text="assemble", command = self.btn_pressed)
        self.button.pack(pady=10)
        
        self.asm_text.focus()

        if(os.path.isfile(BASE_DIR + r"\last_op.txt")):
            self.file_object = open(BASE_DIR + r"\last_op.txt","r")
            for line in self.file_object:
                if(line):
                    self.asm_text.insert(tkinter.END , line)
            self.file_object.close()
        else:
            self.file_object = open(BASE_DIR + r"\last_op.txt","w")
            self.file_object.close()

    def btn_pressed(self):
        #print("btn pressed")
        op_lines_list = []
        op_list_list = []
        label_list=[]
        self.file_object = open(BASE_DIR + r"\last_op.txt","w")
        for i,line in enumerate(self.asm_text.get("1.0",tkinter.END).split("\n")):
            if(line):
                print(i,"   " , line)
                op_lines_list.append(line.strip())
                if(i<len(self.asm_text.get("1.0",tkinter.END).split("\n"))-1):
                    self.file_object.write(line+"\n")
                else:
                    self.file_object.write(line)
        self.file_object.close()
        for i in range(0, len(op_lines_list)):
            op_list = op_to_list(op_lines_list[i] , INST, REG)
            op_list_list.append(op_list)
        print(op_list_list)
        for label in label_list:
            print(label)
        try:
            oplist=oplist_to_mach(op_list_list , INST , REG)
            string=""
            for op in oplist:
                string = string+op+"\n"
            print("string : ",string)
            self.machine_text["state"]="normal"
            self.machine_text.delete("1.0" , tkinter.END)
            self.machine_text.insert(tkinter.END ,string)
            self.machine_text["state"]="disabled"
        except Exception as e:
            self.machine_text["state"]="normal"
            self.machine_text.delete("1.0" , tkinter.END)
            self.machine_text.insert(tkinter.END ,e)
            self.machine_text["state"]="disabled"

        
        
if __name__ == "__main__":
    app = App()
    app.mainloop()