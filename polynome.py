from expression import Expression
 
 
class Polynome(Expression):
    """Polynome represente par une liste de coefficients [a0, a1, a2, ...]."""
 
    def __init__(self, coefficients):
        self.coefficients = coefficients
 
    def evaluer(self, x):
        resultat = 0
        for i in range(len(self.coefficients)):
            resultat += self.coefficients[i] * (x ** i)
        return resultat
 
    def deriver(self):
        if len(self.coefficients) == 1:
            return Polynome([0])
        nouveaux_coefs = []
        for i in range(1, len(self.coefficients)):
            nouveaux_coefs.append(i * self.coefficients[i])
        return Polynome(nouveaux_coefs)
 
    def __str__(self):
        termes = []
        for i in range(len(self.coefficients)):
            coef = self.coefficients[i]
            if coef == 0:
                continue
            if i == 0:
                termes.append(str(coef))
            elif i == 1:
                termes.append(f"{coef}x")
            else:
                termes.append(f"{coef}x^{i}")
        if len(termes) == 0:
            return "0"
        return " + ".join(termes)