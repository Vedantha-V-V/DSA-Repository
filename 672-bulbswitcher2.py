"""
There are 4 buttons where B1:Flips status of all bulbs, B2:Flips status of even bulbs, 
B3: Flips status of odd bulbs and B4: Flips status of bulbs at 3k+1 position
And if n bulbs all initially turned on are given no of unique states of bulbs 
after p presses of buttons Remember any button pressed twice brings the original 
state
"""
class Solution:
    def flipLights(self,n:int,presses:int)->int:
        btn_ops = (0b111111,0b010101,0b101010,0b100100)
        states = set()
        n = min(n,6)
        for btn_comb in range(1<<4):
            btn_pressed = btn_comb.bit_count()
            if btn_pressed<=presses and btn_pressed%2 == presses%2:
                res = 0
                for i,op in enumerate(btn_ops):
                    if(btn_comb>>i)&1:
                        res^=op
                res&=(1<<6)-1
                res>>=(6-n)
                states.add(res)
        return len(states)

if __name__ == "__main__":
    solution = Solution()
    print(solution.flipLights(3,1))