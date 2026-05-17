alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ROTOR_I = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"
ROTOR_II = "AJDKSIRUXBLHWTMCQGZNPYFVOE"
ROTOR_III = "BDFHJLCPRTXVZNYEIWGAKMUSQO"

ROTOR_I_NOTCH = "Q"
ROTOR_II_NOTCH = "E"
ROTOR_III_NOTCH = "V"

REFLECTOR_B = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


def char_to_index(C:str)->int:
    return alphabet.index(C.upper())

def index_to_char(i:int)->str:
    return alphabet[i%26]

def normalize_text(text):
    return text.replace(" ","").upper()

class Plugboard:
    def __init__(self,pairs=None):
        self.mapping={}
        for ch in alphabet:
            self.mapping[ch]=ch
        if pairs:
            for pair in pairs:
                self.add_pair(pair[0], pair[1])
    def add_pair(self,a:str,b:str):
        a=a.upper()
        b=b.upper()
        self.mapping[a]=b
        self.mapping[b]=a

    def swap(self,c:str)->str:
        c=c.upper()
        return self.mapping[c]


class Rotor:
    def __init__(self,wiring,notch,position='A'):
        self.wiring=wiring
        self.notch=notch
        self.position=char_to_index(position)
    def step(self):
        self.position=(self.position+1)%26
    def at_notch(self):
        return index_to_char(self.position)==self.notch
    
    def rotor_forward(self,c:str)->str:
        input_index=char_to_index(c)
        tmp_index=input_index+self.position
        out_index=char_to_index(self.wiring[tmp_index%26])-self.position
        return index_to_char(out_index)
    
    def rotor_backward(self,c:str)->str:
        return index_to_char(self.wiring.index(index_to_char((char_to_index(c)+self.position)%26))-self.position)

class Reflector:
    def __init__(self,wiring:str):
        self.wiring=wiring
    def reflect(self,c:str)->str:
        input_index=char_to_index(c)
        return self.wiring[input_index]


class EnigmaMachine:
    def __init__(self,left,middle,right,reflector,plugboard):
        self.left=left
        self.middle=middle
        self.right=right
        self.reflector=reflector
        self.plugboard=plugboard
    
    def step_rotors(self):
        if self.middle.at_notch():
            self.left.step()
            self.middle.step()
        elif self.right.at_notch():
            self.middle.step()

        self.right.step()
    
    def encrypt_char(self,c:str)->str:
        c=c.upper()
        if c not in alphabet:
            return c
        
        self.step_rotors()
        
        c=self.plugboard.swap(c)
        
        c=self.right.rotor_forward(c)
        c=self.middle.rotor_forward(c)
        c=self.left.rotor_forward(c)
        
        c=self.reflector.reflect(c)

        c=self.left.rotor_backward(c)
        c=self.middle.rotor_backward(c)
        c=self.right.rotor_backward(c)

        c=self.plugboard.swap(c)

        return c
    
    def encrypt_text(self,text:str)->str:
        result=""
        for c in text:
            result+=self.encrypt_char(c)
        return result
def build_machine(positions='AAA',plug_pairs=None):
    left=Rotor(ROTOR_I,ROTOR_I_NOTCH,positions[0])
    middle=Rotor(ROTOR_II,ROTOR_II_NOTCH,positions[1])
    right=Rotor(ROTOR_III,ROTOR_III_NOTCH,positions[2])

    reflector=Reflector(REFLECTOR_B)
    plugboard=Plugboard(plug_pairs)
    return EnigmaMachine(left,middle,right,reflector,plugboard)

machine1 = build_machine(positions="AAA", plug_pairs=["AB", "CD"])
cipher = machine1.encrypt_text("HELLO WORLD")

machine2 = build_machine(positions="AAA", plug_pairs=["AB", "CD"])
plain = machine2.encrypt_text(cipher)

print(cipher)
print(plain)



# def two(inp):
#     L1 = [24,25,26,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23]
#     R1 = [21,3,15,1,19,10,14,26,20,8,16,7,22,4,11,5,17,9,12,23,18,2,25,6,24,13]

#     L2 = [26,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25]
#     R2 = [20,1,6,4,15,3,14,12,23,5,16,2,22,19,11,18,25,24,13,7,10,8,21,9,26,17]
        
#     L3 = [26,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25]
#     R3 = [14,8,18,26,17,20,22,10,3,13,11,4,23,5,24,9,12,25,16,19,6,15,21,2,7,1]