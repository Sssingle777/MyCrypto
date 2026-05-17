# MyCrypto

## Enigma

恩尼格玛机，是古典密码学中的一种典型加密算法，核心原理就是通过字母的置换实现加密，只不过增加了一些机制提升了它的加密复杂度

* 插线板

  * 第一次对字母进行置换，主要就是交换两个字母的位置，形成一个双射

  * ```python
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
    ```

* 转子

  * 这部分是加密的核心，代码里使用了三个转子，右，中，左。

  * 每个转子又是一个双射，且在映射一次后会改变这个双射，具体表现为当转子经过一次映射后会整体向后转动一个位置，形成新一个双射

  * 而每当前一个转子转到指定位置时，后一个转子转动一个位置，从而使加密更加复杂

  * 在经过反射器加密后，又会回过头来继续反向经过转子进行加密。

  * ```python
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
    ```

* 反射器

  * 又是一次字母之间的双射置换。

  * ```python
    class Reflector:
        def __init__(self,wiring:str):
            self.wiring=wiring
        def reflect(self,c:str)->str:
            input_index=char_to_index(c)
            return self.wiring[input_index]
    ```

* 测试代码

  * ```python
    machine1 = build_machine(positions="AAA", plug_pairs=["AB", "CD"])
    cipher = machine1.encrypt_text("HELLO WORLD")
    
    machine2 = build_machine(positions="AAA", plug_pairs=["AB", "CD"])
    plain = machine2.encrypt_text(cipher)
    
    print(cipher)
    print(plain)
    '''
    ILACB BMTBE
    HELLO WORLD
    '''
    ```

  * 
