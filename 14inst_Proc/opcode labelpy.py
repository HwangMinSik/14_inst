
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

def int_to_twocomp(num : str , minlen =None)->str:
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
        print(f"found label : {label} , op is {op}")
        if (label in instdict) or (label in regdict):
            raise Exception("Label name cannot be inst or reg! error label : "+label)
    for key,value in instdict.items():
        loc=  exact_find(op , key)
        if(loc==0):
            retlist.append(key)
            break
    if(loc==-1):
        raise Exception("Incorrect operaton : "+op)
    else:
        op = op[len(key):].strip()
    if(key == "NOP" or key == "ADD" or key == "SUB" or key == "AND" or key == "OR"):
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
        retlist.append(op.strip())
        return retlist
    elif(key=="CBZ" or key=="CBNZ"):
        for reg in op.split(","):
            reglist.append(reg.strip())  #first one is actually imm not reg
        retlist.append(reglist[1])
        retlist.append(reglist[0])
        
        return retlist


        
string = "CBZ X1,label"
print(op_to_list(string , INST , REG))
