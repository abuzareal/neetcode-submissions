class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []

        for op in operations:
            if op == '+':
                if len(scores) > 1:
                    scores.append(scores[-1] + scores[-2])
            elif op == 'D':
                if scores:
                    scores.append(scores[-1] * 2)
            elif op == 'C':
                if scores:
                    scores.pop()
            else:
                scores.append(int(op))
        
        return sum(scores)