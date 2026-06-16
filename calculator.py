class Calculator() :
    """calculas operations"""

    def addition(self,*numbers) :
        """does addition"""
        
        result = 0

        for i in numbers :
            add = i 

            result = add + result
        
        return result

    def subtraction(self,*numbers) :
        """Perform the subtraction task"""

    
        result = numbers[0]

        for i in numbers[1:] :
            result -= i
        
        return result   
    
    def multiplication(self,*numbers) :
        """performs multiplication task"""

        result = 1

        for i in numbers :
            multiplication = i 

            result = result * multiplication

        return result
    
    def division_method(self,*numbers) :
        """performs divison task"""

        result = numbers[0]

        for i in numbers[1:] :
            result /= i

        return result
    
    def check(self) :
        """only for the check of its working or not """
        print("Hello Shivam")