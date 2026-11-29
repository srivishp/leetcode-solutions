class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        answer=[]
        # In Python, range is only start inclusive not end inclusive range([start, end))
        # so, range(1,5) means, once the code reaches 5 it will stop
        # so we must do n+1 to include the desired number
        for i in range(1, n+1):
            if i % 3 == 0 and i % 5 == 0:
                answer.append("FizzBuzz")
            elif i % 3 == 0:
                answer.append("Fizz")
            elif i % 5 ==0:
                answer.append("Buzz")
            else:
                answer.append(str(i))
        return answer
