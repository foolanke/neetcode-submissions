class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        from collections import defaultdict
        d = defaultdict(int)
        ls = []
        stack = []


        for i in range(len(position)):
            d[position[i]] = (target - position[i]) / speed[i]
        for pair in d.items():
            ls.append(pair)
        ls = sorted(ls, reverse=True)

        for car in ls:
            if stack and car[1] <= stack[-1][1]:
                continue
            stack.append(car)
        
        return len(stack)
            


# compute the number of iterations each car will need to reach the end
# map each car to that number, dictionary style
# sort the keys from descending order by position

# walk the keys, start by pushing the first key, then
# if the next has iterations equal or less than, they're in the same fleet
# else they can't catch up, they form the start of a new fleet, push
# onto stack

#count number of items on the stack