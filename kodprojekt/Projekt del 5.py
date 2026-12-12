
class Polynomial:
        
    """
    Representerar ett polynom.

    Koefficienterna anges i stigande potensordning. Exempelvis representerar
    Polynomial([1, 2, 3]) polynomet

        1 + 2x + 3x^2

    Parameters
    ----------
    coefficients : list
        Polynomens koefficienter i stigande potensordning.
    """
    

    def __init__(self, coefficients):
        
        """
        Skapar ett polynom från en lista med koefficienter.

        Parameters
        ----------
        coefficients : list
            Polynomets koefficienter i stigande potensordning.

        Notes
        -----
        Koefficienterna lagras i attributet `coefficients`.
        Överflödiga nollor för de högsta potenserna tas bort.
        Nollpolynomet representeras med en enda koefficient lika med noll.
        """
        self.coefficients = list(coefficients)
        if not self.coefficients:
            self.coefficients = [0]
        while (len(self.coefficients) > 1
            and self.coefficients[-1] == 0):
            self.coefficients.pop()

#P(x) = 1 + 2*x + 3*x**2
#Index      0     1   2
#Koefficient 1    2    3
       

    @property
    def degree(self):
        
        """
        Returnerar polynomets grad.

        Graden bestäms av den högsta potensen med en nollskild koefficient.
        Nollpolynomet definieras i denna uppgift ha graden 0.

        Returns
        -------
        int
            Polynomets grad.
        """
        return len(self.coefficients) -1
        

      


    def __call__(self, x):
        """
        Evaluerar polynomet för ett eller flera värden på x.

        Parameters
        ----------
        x : float or numpy.ndarray
            Värde eller array med värden där polynomet ska evalueras.

        Returns
        -------
        float or numpy.ndarray
            Polynomets värde för angivna x-värden.
        """
        value = x * 0.0
        for power in range(
                len(self.coefficients)):
            coefficients = (
                self.coefficients[power])
            value += coefficients * x**power
        return value



    def __str__(self):
        """
        Returnerar en strängrepresentation av polynomet.

        Returns
        -------
        str
            En sträng som representerar polynomet.
        """
        terms = []
        for power in range(len(self.coefficients)):
            coeff = self.coefficients[power]
            if coeff == 0 and len(self.coefficients) > 1:
                continue
            if power == 0:
                term = f"{abs(coeff)}"
            elif power == 1:
                term = f"{abs(coeff)}x"
            else:
                term = f"{abs(coeff)}x^{power}"
            term.append((coeff < 0, term))
        result = ("-" if terms[0][0] else "") + terms[0][1]
        for negative, term in terms[1:]:
            result += (" - " if negative else " + ") + term
        return result

    def __eq__(self, other):
        
            
        """
        Jämför polynomet med ett annat polynom.

        Två polynom är lika om de har samma koefficienter för samtliga
        potenser.

        Parameters
        ----------
        other : Polynomial
            Polynomet som jämförelsen ska göras med.

        Returns
        -------
        bool
            True om polynomen är lika, annars False.
        """
        if isinstance(other, Polynomial):
            return self.coefficients == other.coefficients
        return False
            




    def __add__(self, other):
        """
        Adderar polynomet med ett annat polynom.

        Parameters
        ----------
        other : Polynomial
            Polynomet som ska adderas.

        Returns
        -------
        Polynomial
            Ett nytt polynom som är summan av de två polynomen.
        """
        n = max(len(self.coefficients), len(other.coefficients))
        result = []
        for i in range(n):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result.append(a+b)
        return Polynomial(result)
                                                 
                                                 


    def __sub__(self, other):
        """
        Subtraherar ett annat polynom från polynomet.

        Parameters
        ----------
        other : Polynomial
            Polynomet som ska subtraheras.

        Returns
        -------
        Polynomial
            Ett nytt polynom som är differensen mellan de två polynomen.
        """
        n = max(len(self.coefficients), len(other.coefficients))
        result = []
        for i in range(n):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result.append(a-b)
        return Polynomial(result)


    def __mul__(self, other):
        
        """
        Multiplicerar polynomet med ett annat polynom.

        Parameters
        ----------
        other : Polynomial
            Polynomet som ska multipliceras med.

        Returns
        -------
        Polynomial
            Ett nytt polynom som är produkten av de två polynomen.
        """
        n = len(self.coefficients) + len(other.coefficients) -1
        result = [0]*n
        for i in range(len(self.coefficients)):
            for j in range(len(other.coefficients)):
                result[i + j] += self.coefficients[i] * other.coefficients[j]   
        return Polynomial(result)
            
                
       
      

    def derivative(self):
        """
        Beräknar polynomets derivata.

        Returns
        -------
        Polynomial
            Ett nytt polynom som är derivatan av polynomet.
        """
        result = []
        for i in range(1, len(self.coefficients)):
            result.append(i * self.coefficients[i])
        return Polynomial(result)
        
        
        


    def antiderivative(self, constant=0):
        """
        Beräknar en primitiv funktion till polynomet.

        Parameters
        ----------
        constant : float, optional
            Integrationskonstant. Standardvärdet är 0.

        Returns
        -------
        Polynomial
            Ett nytt polynom som är en primitiv funktion till polynomet.
        """
        result = [0]*(len(self.coefficients) + 1)
        result[0] = constant
        for i in range(len(self.coefficients)):
            result[i+1] = self.coefficients / (i + 1)
        return Polynomial(result)
      
                

    
    
    def integral(self, x_min, x_max):
        """
        Beräknar polynomets bestämda integral över ett intervall.

        Parameters
        ----------
        x_min : float
            Integralens undre gräns.
        x_max : float
            Integralens övre gräns.

        Returns
        -------
        float
            Värdet på den bestämda integralen.
        """
        F = self.antiderivative()
        return F(x_max) - F(x_min)
      
