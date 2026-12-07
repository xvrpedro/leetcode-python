'''
Increasing Triplet Subsequence
https://leetcode.com/problems/increasing-triplet-subsequence/?envType=study-plan-v2&envId=leetcode-75

Ideia: percorrer a lista e retornar true se houver um triplo crescente, ou seja, três números em ordem crescente, 
caso contrário, retornar false.

Como cheguei: 1) vi os exemplos e analisei como funcionava a lógica;
2) criei variáveis para armazenar os três números em ordem crescente;
3) criei um loop para percorrer a lista e comparar os números com as variáveis (pensando da esquerda para a direita);
4) adicionei a estrutura de controle de fluxo (if/elif/else) que atualiza as variáveis conforme os números são encontrados;
5) corrigi o código para acabar com os erros
6) poli as variáveis e tirei outras que não eram necessárias, para deixar o código mais limpo e eficiente.
7) retornei True se as variáveis estiverem em ordem crescente, caso contrário, retornei False.
'''

class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        st = float("inf")
        nd = float("inf")
        rd = 0

        for num in nums:
            if num <= st:
                st = num
            elif num <= nd:
                nd = num
            else:
                rd = num

        return True if st < nd < rd else False