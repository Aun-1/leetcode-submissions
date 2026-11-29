class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        bank_set = set(bank)                      # O(1) lookups
        if endGene not in bank_set:
            return -1

        queue = deque([startGene])
        visited = {startGene}
        steps = 0
        while queue:
            for _ in range(len(queue)):           # one ring = one mutation
                gene = queue.popleft()
                if gene == endGene:
                    return steps
                for i in range(len(gene)):        # every position
                    for letter in "ACGT":         # every letter
                        next_gene = gene[:i] + letter + gene[i+1:]
                        if next_gene in bank_set and next_gene not in visited:
                            visited.add(next_gene)        # mark when adding
                            queue.append(next_gene)
            steps += 1
        return -1