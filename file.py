class File:
    def __init__(self):
        self.file = []

    def enfiler(self, element):
        self.file.append(element)

    def defiler(self):
        if self.file:
            return self.file.pop(0)

    def estvide(self):
        return self.file == []

    def __str__(self):
        if self.estvide():
            return "File vide"
        return " <- ".join(str(x) for x in self.file) 

    def inverse(self):
        if self.estvide():
            return File()
        
        c = self.defiler()
        
        e = self.inverse()
        
        self.enfiler(c)
        
        e.enfiler(c)
        
        return e

    def nbE(self):
        e = File()
        n = 0
        while not self.estvide():
            e.enfiler(self.defiler())
            n += 1
        while not e.estvide():
            self.enfiler(e.defiler())
        return n

    def somme(self):
        e = File()
        n = 0
        while not self.estvide():
            c = self.defiler()
            e.enfiler(c)
            n += c
        while not e.estvide():
            self.enfiler(e.defiler())
        return n
