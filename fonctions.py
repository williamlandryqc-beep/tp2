from expression import Expression
from operations import Multiplication
from polynome import Polynome
import math

class Sin(Expression):
    """Expression representant sin(u)."""
    def __init__(self, u):
        self.u = u

    def evaluer(self, x):
        return math.sin(self.u.evaluer(x))

    def deriver(self):
        """(sin(u))' = cos(u) * u'"""
        return Multiplication(Cos(self.u), self.u.deriver())

    def __str__(self):
        return f"sin({self.u})"

class Cos(Expression):
    """Expression representant cos(u)."""
    def __init__(self, u):
        self.u = u

    def evaluer(self, x):
        return math.cos(self.u.evaluer(x))

    def deriver(self):
        """(cos(u))' = -sin(u) * u'"""
        moins_un = Polynome([-1])
        return Multiplication(
            Multiplication(moins_un, Sin(self.u)),
            self.u.deriver())

    def __str__(self):
        return f"cos({self.u})"

class Exp(Expression):
    """Expression representant exp(u)."""
    def __init__(self, u):
        self.u = u

    def evaluer(self, x):
        return math.exp(self.u.evaluer(x))

    def deriver(self):
        """(exp(u))' = exp(u) * u'"""
        return Multiplication(Exp(self.u), self.u.deriver())

    def __str__(self):
        return f"exp({self.u})"